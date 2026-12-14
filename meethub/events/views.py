from django.views import generic
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views import View
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.utils import timezone
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from meethub.actions.utils import create_action
from meethub.comments.models import Comment
from meethub.comments.forms import CommentForm

from meethub.events.models import Event
from meethub.events.forms import EventFilterForm, EventForm


# Create your views here.


class EventList(LoginRequiredMixin, generic.ListView):
    model = Event
    template_name = 'events/list_of_events.html'
    context_object_name = 'events'
    paginate_by = 10

    def get_queryset(self):
        queryset = Event.objects.all().order_by('date', 'start_time', 'end_time', 'pk')

        self.hide_completed = self.request.GET.get('hide_completed') == '1'
        if self.hide_completed:
            now = timezone.localtime()
            queryset = queryset.filter(
                Q(date__gt=now.date())
                | Q(date=now.date(), end_time__gt=now.time())
            )

        self.filter_form = EventFilterForm(self.request.GET or None)
        if self.filter_form.is_valid():
            search = self.filter_form.cleaned_data['search']
            category = self.filter_form.cleaned_data['category']
            date = self.filter_form.cleaned_data['date']
            venue = self.filter_form.cleaned_data['venue']

            if search:
                queryset = queryset.filter(
                    Q(name__icontains=search)
                    | Q(details__icontains=search)
                    | Q(venue__icontains=search)
                    | Q(category__name__icontains=search)
                )
            if category:
                queryset = queryset.filter(category=category)
            if date:
                queryset = queryset.filter(date=date)
            if venue:
                queryset = queryset.filter(venue__icontains=venue)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = self.filter_form
        context['hide_completed'] = self.hide_completed

        query_params = self.request.GET.copy()
        query_params.pop('page', None)
        context['pagination_querystring'] = query_params.urlencode()

        hide_completed_off_params = self.request.GET.copy()
        hide_completed_off_params.pop('page', None)
        hide_completed_off_params.pop('hide_completed', None)
        context['hide_completed_off_querystring'] = hide_completed_off_params.urlencode()

        hide_completed_on_params = self.request.GET.copy()
        hide_completed_on_params.pop('page', None)
        hide_completed_on_params['hide_completed'] = '1'
        context['hide_completed_on_querystring'] = hide_completed_on_params.urlencode()
        return context


class EventDisplay(generic.DetailView):
    model = Event
    template_name = 'events/detail.html'
    context_object_name = 'event'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        context['comments'] = self.get_object().comments.all()
        context['attending'] = self.get_object().attendees.all
        return context


class CommentCreate(SuccessMessageMixin, generic.CreateView):
    model = Comment
    template_name = 'events/detail.html'
    fields = ('comment',)
    success_message = 'Comment was added successfully'

    def form_valid(self, form):
        event = get_object_or_404(Event, pk=self.kwargs['pk'])
        form.instance.event = event
        form.instance.created_by = self.request.user
        response = super().form_valid(form)
        create_action(self.request.user, 'added a comment', self.object)
        return response

    def get_success_url(self):
        return reverse_lazy('events:event-detail', kwargs={'pk': self.object.event_id})


class EventDetail(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        view = EventDisplay.as_view()
        return view(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        view = CommentCreate.as_view()
        return view(request, *args, **kwargs)


class EventFormMixin(object):
    pass



class EventCreate(LoginRequiredMixin, SuccessMessageMixin, EventFormMixin, generic.CreateView):
    model = Event
    template_name = 'events/create_form.html'
    form_class = EventForm
    context_object_name = 'event'
    success_message = "%(name)s was created successfully"

    def form_valid(self, form):
        form.instance.creator = self.request.user
        response = super().form_valid(form)
        create_action(self.request.user, 'created a new event', form.instance)
        return response


class EventUpdate(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, generic.UpdateView):
    model = Event
    template_name = 'events/update_form.html'
    template_name_suffix = '_update_form'
    form_class = EventForm
    success_message = "%(name)s was updated successfully"

    def test_func(self):
        event = self.get_object()
        return event.creator == self.request.user

class EventDelete(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Event
    template_name = 'events/delete.html'
    success_url = reverse_lazy('events:event-list')
    context_object_name = 'event'

    def test_func(self):
        event = self.get_object()
        return event.creator == self.request.user

    def form_valid(self, form):
        event_name = self.object.name
        response = super().form_valid(form)
        messages.success(self.request, f'{event_name} was deleted successfully')
        return response


@login_required()
@require_POST
def attend_event(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    attendee = request.user
    event.attendees.add(attendee)
    create_action(attendee, 'is attending', event)
    messages.success(request, 'You are now attending {0}'.format(event.name))
    return redirect('events:event-detail', pk=event.pk)


@login_required()
@require_POST
def not_attend_event(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    attendee = request.user
    event.attendees.remove(attendee)
    create_action(attendee, 'no longer attending', event)
    messages.success(request, 'You are no longer attending {0}'.format(event.name))
    return redirect('events:event-detail', pk=event.pk)

