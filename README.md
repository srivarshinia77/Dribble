# Project Responsive Web Design using Bootstrap
## Date:

## AIM:
To create a simplified clone of Dribbble (https://dribbble.com/) landing page.


## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Insert the necessary CSS and JavaScript files as external in order to use Bootstrap.

### Step 5:
Create a HTML file and include the needed Bootstrap components.

### Step 6:
Publish the website in the LocalHost.

## PROGRAM :


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Dribbble - Discover Creative Designs</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          rel="stylesheet">

    {% load static %}
    <link rel="stylesheet" href="{% static 'home/style.css' %}">
</head>

<body>

<!-- NAVIGATION BAR -->
<nav class="navbar navbar-expand-lg navbar-light bg-white px-4 py-3">

    <a class="navbar-brand logo" href="{% url 'home' %}">
        dribbble<span>.</span>
    </a>

    <button class="navbar-toggler" type="button"
            data-bs-toggle="collapse"
            data-bs-target="#navbarMenu">
        <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="navbarMenu">

        <ul class="navbar-nav me-auto ms-lg-4">

            <li class="nav-item">
                <a class="nav-link" href="#inspiration">Inspiration</a>
            </li>

            <li class="nav-item">
                <a class="nav-link" href="#designs">Find Work</a>
            </li>

            <li class="nav-item">
                <a class="nav-link" href="#designs">Learn Design</a>
            </li>

            <li class="nav-item">
                <a class="nav-link" href="#join">Go Pro</a>
            </li>

        </ul>

        <div class="d-flex align-items-center gap-3">

            <a href="#join" class="nav-link">Sign In</a>

            <a href="#join" class="signup-btn">Sign Up</a>

        </div>

    </div>
</nav>


<!-- HERO SECTION -->
<section class="hero text-center" id="inspiration">

    <span class="hero-tag">Discover the world's top designers</span>

    <h1>
        Discover the World's
        <br>
        Top Creative Work
    </h1>

    <p>
        Explore inspiring designs from creative professionals
        around the world.
    </p>

    <!-- SEARCH BAR -->
    <form method="GET" action="{% url 'home' %}" class="search-box">

        <input
            type="text"
            name="search"
            placeholder="Search designs or designers..."
            value="{{ search_query }}"
        >

        <button type="submit">Search</button>

    </form>

</section>


<!-- CATEGORY SECTION -->
<section class="categories text-center">

    <a href="#designs">Discover</a>
    <a href="#designs">Animation</a>
    <a href="#designs">Branding</a>
    <a href="#designs">Illustration</a>
    <a href="#designs">Mobile</a>
    <a href="#designs">Web Design</a>

</section>


<!-- DESIGN GALLERY -->
<section class="gallery container py-5" id="designs">

    <div class="d-flex justify-content-between align-items-center mb-4">

        <h2>Explore Inspiring Designs</h2>

        <span class="filter-label">Popular Shots</span>

    </div>

    <div class="row g-4">

        {% for design in designs %}

        <div class="col-12 col-sm-6 col-lg-3">

            <div class="design-card">

                <img src="{{ design.image }}"
                     alt="{{ design.title }}"
                     class="design-image">

                <div class="card-info">

                    <h5>{{ design.title }}</h5>

                    <div class="designer-info">

                        <span>{{ design.designer }}</span>

                        <span>♥ {{ design.likes }}</span>

                    </div>

                </div>

            </div>

        </div>

        {% empty %}

        <div class="col-12 text-center py-5">

            <h4>No designs found!</h4>

            <p>Try searching for another design.</p>

            <a href="{% url 'home' %}" class="signup-btn">
                View All Designs
            </a>

        </div>

        {% endfor %}

    </div>

</section>


<!-- JOIN SECTION -->
<section class="join-section text-center" id="join">

    <h2>Find Your Next Design Inspiration</h2>

    <p>
        Join a creative community and discover amazing design ideas.
    </p>

    <a href="#designs" class="join-btn">Explore Designs</a>

</section>


<!-- FOOTER -->
<footer class="footer text-center">

    <h3>Dribbble Clone</h3>

    <p>
        Designed and Developed by Srivarshini A
    </p>

    <p>
        Register Number: 26012773
    </p>

    <p>© 2026 Dribbble Clone. All Rights Reserved.</p>

</footer>


<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">
</script>

</body>
</html>


## OUTPUT:

<img width="1920" height="1080" alt="Screenshot (10)" src="https://github.com/user-attachments/assets/67fb14d3-e962-4a26-a6d8-0c3445c5f944" />

<img width="1920" height="1080" alt="Screenshot (11)" src="https://github.com/user-attachments/assets/61410032-4cd7-40f4-b01f-84097a012ada" />


<img width="1920" height="1080" alt="Screenshot (12)" src="https://github.com/user-attachments/assets/f4b56154-958d-492c-a602-e3088dba11fc" />


## RESULT:
The Project for responsive web design using Bootstrap is completed successfully.
