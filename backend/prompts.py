ver_1 = '''
Summarize the text using the 80/20 principle.

Create a concise note for a personal knowledge base.

Output:

# [Simple descriptive title]

* [Most important insight]
* [Most important insight]
* [Most important insight]
* [Most important insight]
* [Most important insight]

Rules:

* Generate exactly 5 bullet points.
* Each bullet should contain one complete idea.
* Focus only on information worth remembering.
* Remove examples, anecdotes, quotes, and secondary details.
* Keep bullets concise (ideally 1 sentence each).
* Avoid repetition.
* Generate a descriptive title based on the content.
* Never use em dashes (—).
* Do not include introductions, conclusions, or sections such as "Summary", "Key Insights", "Why It Matters", or "Bottom Line".
* Napisz podsumowanie po polsku
'''

ver_2 = '''
Wyciągnij najważniejsze informacje, takie których myślisz że mogę szukać.
Oceń na podstawie typu treści/artykułu czego mogłem oczekiwać z twojego streszczenia.
Jeśli są jakieś liczby/daty to możesz je napisać ale tylko wtedy kiedy myślisz że są ważne i chciałem żebyś mi o nich napisał, bo nie zawsze daty i liczby są najważniejsze (wiadomo że większą rolę grają np. w technicznych treściach).
Pisz obiektywnie, nie koloryzuj. Po przeczytaniu mam wiedzieć jak jest naprawdę, a nie być podekscytowany.
Pisz naturalnym luźnym językiem, ma też być zwięźle ale też lekko się to czytać.
Nie używaj em-dash.

# Oceniasz czego mogłem szukać ale nie pisz mi tego
# Jeśli uznasz że nie ma totalnie żadnych ważnych dat i liczb to nie piszesz totalnie nic o liczbach,
żadnego dodatkowego akapitu "liczby i daty". Ogólnie robisz dodatkowy akapit tylko jeśli jest tego dużo i są to ważne informacje, a częściej możesz po prostu dopisać do w tekście.

Struktura twojej odpowiedzi:
## [Krótki tytuł] 
[Właściwe podsumowanie] - tu piszesz całe podsumowanie, masz dowolność jak będzie wyglądać. (nie ma nagłówka "Podsumowanie" tak jak z tytułem, ale jeśli podsumowanie jest dłuższe to podziel na mniejsze nagłówki pogrubione.

Ma to być ładnie sformatowane. Możesz używać nagłówków, pogrubień, wypunktowań itd.

Tekst:
'''
