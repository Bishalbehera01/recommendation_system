import pandas as pd

def load_data():

    cols = [
        "movie_id","title","release_date","video_release","imdb_url",
        "unknown","Action","Adventure","Animation","Children","Comedy",
        "Crime","Documentary","Drama","Fantasy","Film-Noir","Horror",
        "Musical","Mystery","Romance","Sci-Fi","Thriller","War","Western"
    ]

    df = pd.read_csv(
        "ml-100k/u.item",
        sep="|",
        encoding="latin-1",
        names=cols
    )

    genre_cols = cols[5:]

    def extract_genres(row):
        genres = [g for g in genre_cols if row[g] == 1]
        return ",".join(genres)

    df["genres"] = df.apply(extract_genres, axis=1)


    ratings = pd.read_csv(
        "ml-100k/u.data",
        sep="\t",
        names=["user_id","movie_id","rating","timestamp"]
    )

    avg_ratings = ratings.groupby("movie_id")["rating"].mean().reset_index()
    avg_ratings.rename(columns={"rating": "vote_average"}, inplace=True)

    df = df.merge(avg_ratings, on="movie_id", how="left")

    df["vote_average"] = df["vote_average"].fillna(0)

    
    df["vote_average"] = df["vote_average"] * 2
    df["vote_average"] = df["vote_average"].clip(lower=6)

    df["pop_score"] = 1

    df = df[["movie_id","title","genres","vote_average","pop_score"]]

    return df