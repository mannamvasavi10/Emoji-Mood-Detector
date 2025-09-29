# emoji_mood_detector.py
# Simple sentiment-to-emoji detector using a tiny built-in lexicon.
# Usage: python emoji_mood_detector.py
# Type a sentence and get an emoji representing the mood.

POS_WORDS = {'happy','good','great','awesome','fantastic','love','like','joy','pleasant','yay','wonderful','nice','amazing'}
NEG_WORDS = {'sad','bad','terrible','awful','hate','angry','angst','upset','horrible','worst','miserable','pain','sorrow'}

def score_sentence(s: str) -> int:
    words = [w.strip(".,!?;:()[]"'").lower() for w in s.split()]
    score = 0
    for w in words:
        if w in POS_WORDS:
            score += 1
        if w in NEG_WORDS:
            score -= 1
    # also use simple punctuation cues
    if '!' in s:
        score += 1
    if '...' in s:
        score -= 1
    return score

def emoji_for_score(score: int) -> str:
    if score >= 2:
        return "😄  (Very positive)"
    if score == 1:
        return "🙂  (Positive)"
    if score == 0:
        return "😐  (Neutral)"
    if score == -1:
        return "😕  (Slightly negative)"
    return "😢  (Negative)"

def main():
    print("Emoji Mood Detector")
    print("-------------------")
    try:
        while True:
            s = input("\nType a sentence (or 'exit' to quit): ").strip()
            if not s:
                print("Please type something or 'exit'.")
                continue
            if s.lower() in ('exit','quit'):
                print('Goodbye!')
                break
            sc = score_sentence(s)
            emo = emoji_for_score(sc)
            print(f"Score: {sc} -> {emo}")
    except (KeyboardInterrupt, EOFError):
        print('\nGoodbye!')

if __name__ == '__main__':
    main()
