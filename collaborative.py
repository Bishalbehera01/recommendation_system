import numpy as np

def popularity_score(df):
    """
    Normalize vote_average into 0-1 range
    """
    min_vote = df['vote_average'].min()
    max_vote = df['vote_average'].max()

    df['pop_score'] = (df['vote_average'] - min_vote) / (max_vote - min_vote)

    return df