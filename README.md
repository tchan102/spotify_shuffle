# Spotify Shuffle Algorithm Implementation

A Python implementation of Spotify's shuffle algorithm with two modes: Standard Shuffle and Fewer Repeats.

## Overview

This project implements Spotify's approach to making random feel more human, balancing statistical randomness with listener intuition.

## Features

### Standard Shuffle
Pure mathematical randomness using Python's `random.sample()`. Every track has an equal chance every time you shuffle.

### Fewer Repeats
An enhanced shuffle mode that:
1. Generates multiple random sequences (default: 5)
2. Scores each sequence for "freshness" based on recent listening history
3. Selects the freshest-sounding sequence

The freshness scoring penalizes recently played songs that appear early in the shuffle order, pushing them further down the queue.

## Usage

```python
from main import User

# Create a user with a playlist and recent listening history
user = User(
    recent_history=["Song A", "Song B"],
    playlist=["Song A", "Song B", "Song C", "Song D", "Song E"]
)

# Standard shuffle (pure randomness)
shuffled = user.shuffle(standard=True)

# Fewer repeats (freshness-optimized)
shuffled = user.shuffle(standard=False)
```

## How It Works

The "Fewer Repeats" algorithm:
- Each song in the shuffled sequence is evaluated based on its position and whether it was recently played
- Songs that appear early AND were recently played receive larger penalties
- The penalty formula: `penalty = 1 - (position / playlist_length)`
- The sequence with the highest total freshness score is chosen

## Inspiration

Based on Spotify's blog post: "Shuffle: Making Random Feel More Human"
