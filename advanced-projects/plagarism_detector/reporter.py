import csv
from datetime import datetime


def export_csv_report(results, file_path):
    with open(file_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Generated At", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        writer.writerow(["Overall Similarity (%)", results["overall_score"]])
        writer.writerow(["TF-IDF Score (%)", results["tfidf_score"]])
        writer.writerow(["Sentence Coverage (%)", results["sentence_coverage"]])
        writer.writerow(["Matched Sentences", f"{results['matched_count']} / {results['total_sentences']}"])
        writer.writerow([])
        writer.writerow(["Severity", "Match (%)", "Submission Sentence", "Closest Source Sentence"])

        for match in results["matches"]:
            writer.writerow([
                match["severity"],
                match["score"],
                match["target"],
                match["source"],
            ])