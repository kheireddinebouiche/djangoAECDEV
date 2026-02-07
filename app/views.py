from django.shortcuts import render,redirect
from .models import Notes
from .forms import *

def index(request):
    return render(request,'index.html')

def listeNotes(request):
    ## afficher les notes ordonné par date de création
    liste = Notes.objects.all()
    context = {
        'liste' : liste,
    }
    return render(request,"liste_notes.html",context)


def CreateNote(request):
    forms = NotesForme()
    if request.method =="POST":
        forms = NotesForme(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect('app:listeNotes')
        else:
            return redirect('app:CreateNote')
    context = {
        'forms' : forms,
    }
    return render(request,'create_note.html',context)

def UpdateNote(request, pk):
    obj = Notes.objects.get(id = pk)
    form = NotesForme(instance=obj)

    if request.method =="POST":
        form = NotesForme(request.POST,instance=obj)
        if form.is_valid():
            form.save()
            return redirect('app:listeNotes')
        else:
            return redirect('app:UpdateNote', pk)
        
    context = {
        'form':form,
    }
    return render(request,'update_note.html',context)

def DeleteNote(request, pk):
    obj = Notes.objects.get(id = pk)
    obj.delete()
    return redirect('app:listeNotes')
