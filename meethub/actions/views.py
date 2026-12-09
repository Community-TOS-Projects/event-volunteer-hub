from django.shortcuts import render
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from meethub.actions.models import Action


# Create your views here.
class NotificationList(LoginRequiredMixin, ListView):
    model = Action
    template_name = 'actions/notifications.html'
    context_object_name = 'actions'

    def get_queryset(self):
        return Action.objects.exclude(user=self.request.user)
