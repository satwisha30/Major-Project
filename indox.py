import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Create Sample Dataset
data = {
    'movie_title': [
        'Avengers',
        'Iron Man',
        'Captain America',
        'Thor',
        'Batman',
        'Superman',
        'Spiderman',
        'Hulk',
        'Doctor Strange',
        'Black Panther'
    ],
    'genre': [
        'action superhero',
        'action superhero tech',
        'action superhero patriot',
        'action superhero fantasy',
        'action superhero dark',
        'action superhero alien',
        'action superhero teen',
        'action superhero monster',
        'action superhero magic',
        'action superhero africa'
    ]
}