import pandas as pd

def load_ratings():
    ratings = pd.read_csv(
        "ml-100k/u.data",
        sep="\t",
        names=["user_id","movie_id","rating","timestamp"]
    )
    return ratings


def evaluate_model(recommended_movies, actual_ids):
    recommended_ids = recommended_movies["movie_id"].tolist()

    hits = len(set(recommended_ids) & set(actual_ids))

    precision = hits / len(recommended_ids) if recommended_ids else 0
    recall = hits / len(actual_ids) if actual_ids else 0

    return precision, recall