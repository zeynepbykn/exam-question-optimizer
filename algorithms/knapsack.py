from models import Question, SelectionResult


def knapsack(
    questions: list[Question],
    time_limit: int
) -> SelectionResult:

    if time_limit < 0:
        raise ValueError("Sınav süresi negatif olamaz.")

    # Toplam soru sayısını al.
    n = len(questions)

    # DP tablosunu sıfırlarla oluştur.
    # Satırlar soruları, sütunlar sınav süresini temsil eder.
    dp = [[0] * (time_limit + 1) for _ in range(n + 1)]

    # 1. AŞAMA: Dinamik programlama tablosunu doldur.
    for i in range(1, n + 1):

        question = questions[i - 1]
        duration = question.duration
        value = question.value

        for t in range(time_limit + 1):

            # Soru mevcut süreye sığıyorsa iki ihtimali karşılaştır.
            if duration <= t:

                # Soruyu seçmezsek elde edilecek değer.
                exclude = dp[i - 1][t]

                # Soruyu seçersek elde edilecek değer.
                include = value + dp[i - 1][t - duration]

                # En yüksek eğitsel değeri tabloya kaydet.
                dp[i][t] = max(exclude, include)

            else:

                # Soru süreye sığmıyorsa önceki değeri koru.
                dp[i][t] = dp[i - 1][t]

    # 2. AŞAMA: Geri izleme ile seçilen soruları bul.
    selected_questions = []
    remaining_time = time_limit

    for i in range(n, 0, -1):

        # Değer önceki satırdan farklıysa bu soru seçilmiştir.
        if dp[i][remaining_time] != dp[i - 1][remaining_time]:

            question = questions[i - 1]

            selected_questions.append(question)

            # Seçilen sorunun süresini kalan süreden çıkar.
            remaining_time -= question.duration

    # Soruları giriş listesindeki sıralarına döndür.
    selected_questions.reverse()

    # 3. AŞAMA: Ortak sonuç modelini oluştur.
    total_duration = time_limit - remaining_time
    total_value = dp[n][time_limit]

    return SelectionResult(
        selected_questions=selected_questions,
        total_duration=total_duration,
        total_value=total_value
    )
