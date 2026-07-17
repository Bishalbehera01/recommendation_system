from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def build_similarity(df):

    tfidf = TfidfVectorizer(stop_words='english')

    tfidf_matrix = tfidf.fit_transform(df['genres'])

    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix )

    return cosine_sim


