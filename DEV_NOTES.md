\##Every lesson will follow this pattern:



1\. Theory

&#x20;       ↓

2\. Design

&#x20;       ↓

3\. Code

&#x20;       ↓

4\. Test

&#x20;       ↓

5\. Reflection (DEV\_NOTES)



\###########################################################################

"Whose responsibility is this?"



urls.py → Routing

views.py → Logic

models.py → Data

Templates → Presentation



Every file has one job.





\###########################################################################



\# Kamran's Django Learning Notes





\# Lesson 1 - Django Architecture

\##Keywords

\- Project

\- App

\- urls.py

\- views.py

\- Template



A Django project is the whole website.



A Django app is a section of the website.



One project can have many apps.



Example:



Project

│

├── Website App

├── Blog App

└── Contact App



\---



\# Lesson 2 - URL Routing



\#Keywords



When a user enters a URL, Django looks inside urls.py.



urls.py decides which view should handle the request.



Example:



Browser

&#x20;   │

&#x20;   ▼

urls.py

&#x20;   │

&#x20;   ▼

views.py

&#x20;   │

&#x20;   ▼

models.py (optional)

&#x20;   │

&#x20;   ▼

template

&#x20;   │

&#x20;   ▼

Browser

\---



\# Lesson 3 - Views



A view is a Python function.



The view contains the application logic.



It decides which template should be displayed.



Example:



def home(request):

&#x20;   return render(request, "home.html")



\---



\# Lesson 4 - Templates



Templates contain HTML.



Templates are responsible for displaying information.



Templates should not contain application logic.



\---



\# Lesson 5 - Base Template



base.html is the master layout.



Every page inherits from it.



Advantages:



\- No duplicate navigation

\- No duplicate footer

\- Easy maintenance



\---



\# Lesson 6 - Models



\#Keywords

\- Model

\- Database

\- Migration

\- ORM

\- SQLite





A model represents data.



Django converts models into database tables.



Example:



class Skill(models.Model):

&#x20;   name

&#x20;   category

&#x20;   level

&#x20;   description



\---



\# Lesson 7 - Migrations



makemigrations



Creates instructions describing changes to the database.



migrate



Applies those instructions and creates or updates the database.



\---



\# Lesson 8 - Django Admin



Django Admin allows me to manage my database through a web interface.



I don't need to write SQL manually.



I can:



\- Add data

\- Edit data

\- Delete data



\# Lesson 9 - Git



Git is version control.



git init



Creates a Git repository.



git add



Adds files to the staging area.



git commit



Creates a snapshot of the project.





\# Lesson 9 - Dynamic Web Applications



Before:



The Skills page was hardcoded in HTML.



Every new skill required editing skills.html.



After:



The Skills page gets data from the database.



The view asks the Skill model for all skills.



The model retrieves the data from SQLite.



The template displays the skills using a loop.



Advantages:



\- Easier to maintain

\- No hardcoded data

\- Content can be managed through Django Admin

\- The website updates automatically when new records are added





\###########################################################################

Lesson 10 – MVC / MVT Pattern



Write this in your own words:



A URL sends the request to a view.



The view contains the application logic.



The view asks the model for data.



The model communicates with the database.



The view passes the data to the template.



The template generates HTML for the browser.



If you can explain that flow without looking at notes, you've understood one of the most important ideas in Django.





\######################################################################################################################################





This is called Separation of Responsibilities



Every part of Django has one job.



Component	Responsibility

urls.py	Decide which view to run

views.py	Get data and choose a template

models.py	Talk to the database

Template	Display the data

Browser	Show the final webpage



This is why Django applications stay organised as they grow.



\###########################################################################

