# 🎬 Movie Recommender System

A content-based movie recommendation web application built with **Python and Streamlit** that suggests movies based on similarities in genres, keywords, cast, crew, and descriptions.

Discover movies similar to the ones you already love!

\<p align="center">
&#x20; \<a href="YOUR_STREAMLIT_APP_URL">🚀 Live Demo\</a> •
&#x20; \<a href="[https://github.com/Farhana-Pathan/Recommender-System](https://github.com/Farhana-Pathan/Recommender-System)">💻 GitHub Repository\</a>
\</p>

---

## 📌 Overview

The Movie Recommender System uses **Content-Based Filtering** to recommend movies based on their content and characteristics.

Users can select a movie from the available collection and receive five similar movie recommendations, along with their posters.

The application uses a precomputed similarity matrix to generate recommendations and the TMDB API to retrieve movie poster information.

## ✨ Features

- **Movie Selection:** Choose a movie from the available movie collection.
- **Content-Based Recommendations:** Discover five movies similar to your selected movie.
- **Similarity Matching:** Uses movie genres, keywords, cast, crew, and overview information.
- **Movie Posters:** Fetches poster images using The Movie Database (TMDB) API.
- **Interactive Interface:** Simple and user-friendly Streamlit interface.
- **Optimized Similarity Matrix:** Uses a Float32 similarity matrix to reduce storage requirements.
- **Cloud Deployment:** Accessible through Streamlit Community Cloud.

## 🖥️ Application Preview

\<!-- Add your application screenshot here -->

\<p align="center">   \<img src="screenshots/movie-recommender.png" alt="Movie Recommender System application preview" width="850"> \</p>

## ⚙️ How It Works

The project follows a Content-Based Filtering approach.

1. **Data Preparation:** Movie information is combined from the movies and credits datasets.
2. **Feature Extraction:** Relevant information such as genres, keywords, cast, crew, and overview is processed.
3. **Text Processing:** Movie information is combined into tags, and stemming is applied using NLTK's Porter Stemmer.
4. **Vectorization:** CountVectorizer converts the movie tags into numerical vectors.
5. **Similarity Calculation:** Cosine Similarity calculates the similarity between movies.
6. **Recommendation:** The system retrieves the five most similar movies, excluding the selected movie itself.

### Recommendation Workflow

```text
       Movie Dataset
             |
             v
       Data Cleaning
             |
             v
      Feature Extraction
             |
             v
       Text Processing
             |
             v
      CountVectorizer
             |
             v
     Cosine Similarity
             |
             v
      Similarity Matrix
             |
             v
       Movie Selection
             |
             v
   Top 5 Recommendations
             |
             v
      Display Posters
```

## 🛠️ Technologies Used

| Technology   | Purpose                                    |
| ------------ | ------------------------------------------ |
| Python       | Core programming language                  |
| Pandas       | Data manipulation and preprocessing        |
| NumPy        | Numerical operations and similarity matrix |
| Scikit-learn | CountVectorizer and cosine similarity      |
| NLTK         | Text stemming using Porter Stemmer         |
| Streamlit    | Web application interface                  |
| Requests     | TMDB API integration                       |
| Pickle       | Saving and loading processed data          |
| Git & GitHub | Version control and project hosting        |

## 📂 Project Structure

```text
Movie-Recommender-System/
│
├── movies-recommender-system/
│   ├── app.py
│   ├── requirements.txt
│   ├── movies.pkl
│   ├── movies_dict.pkl
│   ├── similarity.pkl
│   │
│   └── .streamlit/
│       └── secrets.toml
│
├── notebooks/
│   └── Movie_Recommender_System.ipynb
│
├── .gitignore
└── README.md
```

**Note:** `secrets.toml` is stored locally and excluded from Git. It is not included in the public repository.

## 🚀 Getting Started

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Farhana-Pathan/Recommender-System.git
```

### 2. Navigate to the Application Directory

```bash
cd Recommender-System/movies-recommender-system
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure TMDB API Key

Create a `.streamlit` folder inside the application directory and create a `secrets.toml` file inside it.

Add your TMDB API key:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

You can request your own API credentials from [TMDB](https://www.themoviedb.org/settings/api).

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

- Hosting: Streamlit Community Cloud
- Source Code: GitHub
- API Credentials: Streamlit Secrets

**Live Application:** [Open Movie Recommender System](https://movie-recommender-system-p1.streamlit.app/)

## 🔮 Future Enhancements

- Add movie search functionality.
- Display movie ratings, release dates, and descriptions.
- Improve recommendation diversity.
- Add genre-based filtering.
- Enhance the interface with additional movie details.
- Explore hybrid recommendation techniques.

## 🙌 Acknowledgements

- [The Movie Database (TMDB)](https://www.themoviedb.org/) for movie information and poster images.
- [Scikit-learn](https://scikit-learn.org/) for machine learning utilities.
- [Streamlit](https://streamlit.io/) for simplifying web application development.

---

## 👩‍💻 Author

**Farhana Pathan**

B.Sc. Computer Science Student | Aspiring Software Developer

- GitHub: [@Farhana-Pathan](https://github.com/Farhana-Pathan)

---

\<p align="center">   If you find this project interesting, consider giving it a ⭐ on GitHub! \</p>
