from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from item.models import Item
from .models import Conversation, ConversationMessage
from .forms import ConversationMessageForm

# Create your views here.
@login_required
def new_conversation(request, item_id=None):
    item = get_object_or_404(Item, id=item_id)

    if item.created_by == request.user:
        return redirect('dashboard:index')
    
    conversations = Conversation.objects.filter(item=item, members=request.user)
    if conversations.exists():
        conversation = conversations.first()
        return redirect('conversation:conversation_detail', conversation_id=conversation.id)
    if request.method == 'POST':

        form = ConversationMessageForm(request.POST)
        
        if form.is_valid():
            conversation = Conversation.objects.create(item=item)
            conversation.members.add(request.user, item.created_by)
            conversation.save()
            message = form.save(commit=False)
            message.conversation = conversation
            message.created_by = request.user
            message.save()
            
            return redirect('item:detail', item_id=item.id)
    else:
        form = ConversationMessageForm()

    return render(request, 'conversation/new_conversation.html', 
                  {'item': item, 'form': form})

@login_required
def inbox(request):
    conversations = Conversation.objects.filter(members=request.user)
    
    return render(request, 'conversation/inbox.html', 
                  { 'conversations': conversations})

@login_required
def conversation_detail(request, conversation_id):
    conversation = get_object_or_404(Conversation, id=conversation_id, members=request.user)
    
    if request.method == 'POST':
        form = ConversationMessageForm(request.POST)
        
        if form.is_valid():
            message = form.save(commit=False)
            message.conversation = conversation
            message.created_by = request.user
            message.save()

            conversation.save()
            
            return redirect('conversation:conversation_detail', conversation_id=conversation.id)
    else:
        form = ConversationMessageForm()
    return render(request, 'conversation/conversation_detail.html', 
                  {'conversation': conversation,
                   'form': form})