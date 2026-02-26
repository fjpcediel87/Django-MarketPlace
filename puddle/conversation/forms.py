from django import forms

from .models import ConversationMessage

class ConversationMessageForm(forms.ModelForm):
    class Meta:
        model = ConversationMessage
        fields = ['content']
        widgets = {
            'content': forms.Textarea(
                attrs={'rows': 3,
                        'placeholder': 'Type your message here...',
                        'class': 'w-full py-4 px-6 border border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500'}),
        }