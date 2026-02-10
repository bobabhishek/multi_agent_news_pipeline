from pipeline.news_pipeline import NewsPipeline
from datetime import datetime

def main():
    print("\n" + "=" * 70)
    print("📰  MULTI-AGENT NEWS PIPELINE  |  ENTERPRISE CLI")
    print("=" * 70)

    topic = input("📌 Enter news topic: ").strip()
    if not topic:
        print("❌ Topic cannot be empty")
        return

    print("\n" + "-" * 70)
    print(f"🕒 Started at : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🧠 Topic     : {topic}")
    print("⚙️  Agents   : Research → Summarizer → Reporter")
    print("-" * 70)

    pipeline = NewsPipeline()
    print("\n⏳ Processing through agents...\n")

    result = pipeline.run(topic)

    print("\n" + "=" * 70)
    print("📝 FINAL NEWS ARTICLE")
    print("=" * 70 + "\n")

    print(result)

    print("\n" + "=" * 70)
    print("✅ Pipeline execution completed successfully")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()
