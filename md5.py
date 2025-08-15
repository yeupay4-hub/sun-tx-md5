import math
from collections import Counter

def find_repeat_patterns(md5: str) -> int:
    count = 0
    for i in range(len(md5) - 2):
        if md5[i] == md5[i+1] or md5[i] == md5[i+2]:
            count += 1
    return count

def find_sequences(md5: str) -> int:
    count = 0
    for i in range(len(md5) - 2):
        c1, c2, c3 = ord(md5[i]), ord(md5[i+1]), ord(md5[i+2])
        if (c1+1 == c2 and c2+1 == c3) or (c1-1 == c2 and c2-1 == c3):
            count += 1
    return count

def get_char_distribution(md5: str) -> dict:
    return Counter(md5)

def calculate_entropy(dist: dict) -> float:
    entropy = 0.0
    total = sum(dist.values())
    for count in dist.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

def calculate_skewness(dist: dict) -> float:
    values = list(dist.values())
    mean = sum(values) / len(values)
    sum3 = sum((x - mean)**3 for x in values)
    sum2 = sum((x - mean)**2 for x in values)
    n = len(values)
    if sum2 == 0:
        return 0
    return (sum3 / n) / ((sum2 / n)**1.5)

def normalize_probabilities(probs: dict):
    total = sum(probs.values())
    if total == 0:
        return
    for k in probs:
        probs[k] = round((probs[k] / total) * 100)

def quantum_analysis(md5: str):
    charCodes = [ord(c) for c in md5]
    total_sum = sum(charCodes)
    product_mod = 1
    for c in charCodes:
        product_mod = (product_mod * c) % 100000
    xor_val = 0
    for c in charCodes:
        xor_val ^= c

    taiProb = 50 + (total_sum % 23) - (product_mod % 7) + (xor_val % 11)
    pointProbs = {}
    for i in range(3, 19):
        base = abs(10 - (i % 17)) * 2
        adjusted = base + (total_sum % 5) - (xor_val % 3)
        pointProbs[i] = max(1, min(30, adjusted))
    normalize_probabilities(pointProbs)
    return {"taiProb": max(10, min(90, taiProb)), "pointProbs": pointProbs}

def neural_analysis(md5: str):
    evenChars = sum(1 for i in range(len(md5)) if i % 2 == 0)
    oddChars = 32 - evenChars
    vowelCount = sum(1 for c in md5 if c in "aeiouAEIOU")
    digitCount = sum(1 for c in md5 if c.isdigit())

    taiProb = 50 + (evenChars - oddChars) + (vowelCount * 2) - (digitCount * 1.5)
    pointProbs = {}
    for i in range(3, 19):
        base = 15 - abs(i - 10.5)
        adjusted = base + (evenChars % 3) - (oddChars % 2) + (vowelCount % 4)
        pointProbs[i] = max(1, min(25, adjusted))
    normalize_probabilities(pointProbs)
    return {"taiProb": max(15, min(85, taiProb)), "pointProbs": pointProbs}

def crypto_analysis(md5: str):
    uniqueChars = len(set(md5))
    repeatPatterns = find_repeat_patterns(md5)
    seqPatterns = find_sequences(md5)
    taiProb = 50 + (uniqueChars - 16) + (repeatPatterns * 2) - (seqPatterns * 3)
    pointProbs = {}
    for i in range(3, 19):
        base = 12 - abs(i - ((uniqueChars % 16) + 3))
        adjusted = base + (repeatPatterns % 5) - (seqPatterns % 3)
        pointProbs[i] = max(1, min(20, adjusted))
    normalize_probabilities(pointProbs)
    return {"taiProb": max(20, min(80, taiProb)), "pointProbs": pointProbs}

def statistical_analysis(md5: str):
    dist = get_char_distribution(md5)
    entropy = calculate_entropy(dist)
    skewness = calculate_skewness(dist)
    taiProb = 50 + (entropy * 5) - (skewness * 8)
    pointProbs = {}
    for i in range(3, 19):
        base = 10 + (entropy * 2) - abs(i - (skewness * 5 + 9))
        pointProbs[i] = max(1, min(15, round(base)))
    normalize_probabilities(pointProbs)
    return {"taiProb": max(25, min(75, taiProb)), "pointProbs": pointProbs}

def combine_point_probabilities(*probArrays):
    combined = {i:0 for i in range(3,19)}
    weights = [0.35, 0.30, 0.20, 0.15]
    for probs, w in zip(probArrays, weights):
        for i in range(3,19):
            combined[i] += probs[i] * w
    normalize_probabilities(combined)
    return combined

def calculate_vip_points(md5: str) -> int:
    points = 0
    uniqueChars = len(set(md5))
    points += uniqueChars * 1.5
    digitCount = sum(1 for c in md5 if c.isdigit())
    points += digitCount * 2
    letterCount = sum(1 for c in md5 if c.isalpha())
    points += letterCount * 1.2
    points -= find_repeat_patterns(md5) * 0.5
    points -= find_sequences(md5) * 0.8
    points = max(0, min(100, round(points)))
    return points

def analyze_md5_supervip(md5: str):
    q = quantum_analysis(md5)
    n = neural_analysis(md5)
    c = crypto_analysis(md5)
    s = statistical_analysis(md5)

    combinedTai = (q["taiProb"]*0.35 + n["taiProb"]*0.30 +
                   c["taiProb"]*0.20 + s["taiProb"]*0.15)
    combinedPoints = combine_point_probabilities(q["pointProbs"], n["pointProbs"], c["pointProbs"], s["pointProbs"])
    vip = calculate_vip_points(md5)
    finalTaiProb = max(5, min(95, round(combinedTai)))
    return {"taiProbability": finalTaiProb, "pointProbabilities": combinedPoints, "vipPoints": vip}

def get_suggestion(taiProb: int) -> str:
    if taiProb > 75: return "TÀI mạnh, nên đặt lớn"
    if taiProb > 60: return "TÀI chiếm ưu thế, có thể đặt vừa"
    if taiProb > 50: return "TÀI nhẹ, cân nhắc đặt nhỏ"
    if taiProb > 40: return "XỈU nhẹ, cân nhắc đặt nhỏ"
    if taiProb > 25: return "XỈU chiếm ưu thế, có thể đặt vừa"
    return "XỈU mạnh, nên đặt lớn"

def main():
    md5 = input("Nhập mã MD5 (32 ký tự): ").strip()
    if len(md5) != 32:
        print("❌ Mã MD5 không hợp lệ!")
        return

    result = analyze_md5_supervip(md5)
    taiProb = result["taiProbability"]
    vipPoints = result["vipPoints"]
    pointProbs = result["pointProbabilities"]
    prediction = "TÀI ⚫" if taiProb >= 50 else "XỈU ⚪"

    print("\n📌 KẾT QUẢ PHÂN TÍCH MD5 📌")
    print("MD5:", md5)
    print("Dự đoán:", prediction)
    print("Xác suất:", taiProb, "%")
    print("Điểm VIP:", vipPoints)
    print("Gợi ý:", get_suggestion(taiProb))
    print("\n🎲 Top 3 điểm có xác suất cao:")
    sortedPoints = sorted(pointProbs.items(), key=lambda x: x[1], reverse=True)
    for p, prob in sortedPoints[:3]:
        print(f" - {p}: {prob}%")

if __name__ == "__main__":
    main()
