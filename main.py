from data_loader import load_data
from content_based import build_similarity
from collaborative import popularity_score
from ensemble import hybrid_recommend
from evaluation import evaluate_model
import pandas as pd


def main():

    df = load_data()

    df = popularity_score(df)

    cosine_sim = build_similarity(df)

    # Generate recommendations
    recommendations = hybrid_recommend("Toy Story (1995)", df, cosine_sim)

    print("Recommended Movies:")
    print(recommendations)

    # Convert recommended titles to list
    recommended_movies = recommendations["movie_id"].tolist()

    # Load ratings from dataset
    ratings = pd.read_csv(
        "ml-100k/u.data",
        sep="\t",
        names=["user_id", "movie_id", "rating", "timestamp"]
    )

    user_id = 1
    liked_movies = ratings[
    (ratings["user_id"] == user_id) & (ratings["rating"] >= 7)
    ]["movie_id"].tolist()
   
    precision, recall = evaluate_model(
        recommended_movies,
        liked_movies
    )

    print("\nModel Evaluation")
    print("Precision:", precision) 
    print("Recall:", recall)


if __name__ == "__main__":
    main()