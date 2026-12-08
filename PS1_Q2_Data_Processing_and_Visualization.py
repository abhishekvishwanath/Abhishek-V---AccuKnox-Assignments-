import requests
import matplotlib.pyplot as plt

API_URL = "https://raw.githubusercontent.com/abhishekvishwanath/Abhishek-V---AccuKnox-Assignments-/main/data/scores.json"
SAMPLE = [
    {"name": "Asha", "score": 88}, {"name": "Rahul", "score": 72},
    {"name": "Meera", "score": 95}, {"name": "Kiran", "score": 64},
    {"name": "Vikram", "score": 81},
]


def fetch_scores():
    try:
        r = requests.get(API_URL, timeout=10)
        r.raise_for_status()
        return r.json()
    except (requests.RequestException, ValueError):
        print("API unavailable; using sample data")
        return SAMPLE


def plot_scores(data):
    names = [d["name"] for d in data]
    scores = [d["score"] for d in data]
    avg = sum(scores) / len(scores)
    print(f"Average score: {avg:.2f}")

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, scores, color="#4C72B0")
    plt.axhline(avg, color="red", linestyle="--", label=f"Average = {avg:.1f}")
    plt.bar_label(bars)
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()
    plt.savefig("scores_chart.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    plot_scores(fetch_scores())
