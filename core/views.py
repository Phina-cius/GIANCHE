from django.shortcuts import render

# Create your views here.

#function to render the home page
def home_page(request):
    return render(request,'index.html') 


#function to render the about page
def about_page(request):
    return render(request,'about.html')


#function to render the contact page
def contact_page(request):
    return render(request,'contact.html')

#function to render the privacy page
def privacy_page(request):
    return render (request , 'privacy.html')

#function to render the project detailed page
def project_details_page(request):
    return render (request ,'project-details.html')

#function to render the project page 
def projects_page(request):
    return render(request ,'projects.html')

#function to render the qoute 
def qoute_page(request):
    return render(request,'quote.html')

#the function to render the service details
def service_details_page(request):
    return render (request,'service-details.html')

#function to render the service page
def service_page(request):
    return render(request,'services.html')

#function to render the starter page
def starter_page(request):
    return render (request,'starter-page.html')

#function to render the team page
def team_page(request):
    return render(request,'team.html')

#function to render the terms
def terms(request):
    return render(request, 'terms.html')



