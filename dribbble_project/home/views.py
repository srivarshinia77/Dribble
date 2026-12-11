from django.shortcuts import render

def home(request):

    designs = [
        {
            'title': 'Creative Website Design',
            'designer': 'Alex Morgan',
            'likes': 245,
            'image': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=700'
        },
        {
            'title': 'Modern Dashboard',
            'designer': 'Sarah James',
            'likes': 189,
            'image': 'https://images.unsplash.com/photo-1559028006-448665bd7c7f?w=700'
        },
        {
            'title': 'Creative Branding',
            'designer': 'John Smith',
            'likes': 320,
            'image': 'https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=700'
        },
        {
            'title': 'Mobile App Design',
            'designer': 'Emily Rose',
            'likes': 156,
            'image': 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9?w=700'
        },
        {
            'title': 'Workspace Inspiration',
            'designer': 'David Lee',
            'likes': 278,
            'image': 'https://images.unsplash.com/photo-1497366216548-37526070297c?w=700'
        },
        {
            'title': 'Creative Portfolio',
            'designer': 'Olivia Green',
            'likes': 412,
            'image': 'https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?w=700'
        },
        {
            'title': 'Product Design',
            'designer': 'Michael Scott',
            'likes': 198,
            'image': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=700'
        },
        {
            'title': 'Graphic Inspiration',
            'designer': 'Sophia White',
            'likes': 350,
            'image': 'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=700'
        }
    ]

    search_query = request.GET.get('search', '')

    if search_query:
        designs = [
            design for design in designs
            if search_query.lower() in design['title'].lower()
            or search_query.lower() in design['designer'].lower()
        ]

    context = {
        'designs': designs,
        'search_query': search_query,
    }

    return render(request, 'home/index.html', context)