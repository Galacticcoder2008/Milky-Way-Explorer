# Milky Way Explorer Website
#### Video Demo:  https://youtu.be/0XyuQAGF_Js
#### Description:
#### Milky Way Explorer

The Milky Way Explorer is a website that introduces users to our home galaxy through short explanations, images, facts and a small trivia quiz. I chose this topic because of my interest in astronomy and astrophysics, and because space is a visually exciting subject to build a website around. My goal was to make a decent interactive website that displays interesting stuff about the milky way.

The project is built with Python and Flask on the back end, and HTML, CSS, JavaScript, Bootstrap and Jinja on the front end. A SQL database stores the information about the celestial objects shown in the gallery.

**Features**

The website has four main sections - Home(index page), Facts, Quizzeria and Gallery.

Home gives a general introduction to the Milky Way and briefly describes its main parts. It is the starting point for someone who knows little about the galaxy.

Facts displays a list of facts about the Milky Way for visitors who want to read more about it.

Quizzeria is a trivia section with four closed-ended questions. Two are multiple choice, and the other two ask the user to type an answer. Typed answers are not case-sensitive, so capitalization never costs the user a point. A correct response turns green and displays "Correct!", while a wrong one turns red and displays "Incorrect!". This instant feedback is handled in JavaScript using click events and DOM manipulation.

Gallery is the most dynamic part of the website. A dropdown menu lets the user choose a category, such as stars, nebulae, exoplanets etc. Each category page then offers a second dropdown listing objects of that chosen type. When the user picks one, an image card bearing its name appears. The card enlarges, moves and rotates in a playful entrance, settles briefly, and then floats smoothly until the user chooses something else. Each image card also bears the distance in AU from Earth for each celestial body. Below it, a short text consisting of 3 lines give additional info about it.

**Files**

app.py is the heart of the application. It runs the Flask server, handles the site's pages, retrieves information from the database and passes it to the Jinja templates.

facts.db is the database behind the gallery. It has seven tables: stars, nebulae, exoplanets, openclusters, globularclusters, dwarfplanets and others. All share the same columns: name, num, fact, dist and unit. The fact column holds the description, while dist and unit store the distance and its unit of measurement separately.

The static/ folder holds the images used across the website.

The templates/ folder holds the HTML files:

- layout.html is the base layout that provides the structure shared across the site, so common elements do not have to be rewritten on every page.
* index.html is the home page.
+ facts.html displays the list of Milky Way facts.
- trivia.html contains the Quizzeria questions and the logic that checks answers.
* gallerylayout.html is the shared template for the gallery pages.
+ stars.html, nebulae.html and exoplanets.html are the gallery pages for stars, nebulae and exoplanets.
* openclusters.html and globularclusters.html cover the two kinds of star clusters.
- dwarfplanets.html is the gallery page for dwarf planets.
+ other.html covers objects that do not fit the other categories.

**Design Choices**

The most important decision was to build the gallery around one shared template instead of designing every category page separately. Separate designs would have meant repeating almost the same code seven times, and any change to the card or dropdown would have needed to be made in every copy. With gallerylayout.html and Jinja, the content changes according to the chosen category and object while the structure stays the same. This reduces redundancy and gives every gallery page a uniform look.

I used Bootstrap extensively for the navigation bar, headers, buttons, image cards and background image fitting, which helped keep the design consistent. For the gallery cards, I wanted something with more personality than the standard components, so I wrote my own CSS @keyframes animations for the entrance and floating effects.

**Challenges and Future Improvements**

Almost every part of this project felt challenging in its own way, but debugging was the biggest headache. The website brings together Python, SQL, Jinja, HTML, CSS and JavaScript, so building it meant making many different pieces work together.

In the future, I would like to add a custom 2D space game that runs inside the browser. It would give visitors another way to explore the theme and make the website even more interactive.

**Credits**

Wikipedia was the main source of the facts and images, with some images found through Google Images. This project was completed as the final project for CS50x, Harvard's introduction to computer science.

**Copyrights**
&copy; All Rights Reserved H Jatin Vikash


