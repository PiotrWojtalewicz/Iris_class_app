# Iris Class App

Prosta aplikacja ML do rozpoznawania gatunku irysa na podstawie czterech pomiarów kwiatu. Użytkownik podaje wartości w formularzu Streamlit, a zapisany pipeline scikit-learn wykonuje predykcję.

Projekt edukacyjny rozwijany w ramach przejścia od analizy danych do tworzenia i wdrażania aplikacji ML.

## Co robi aplikacja?

- Przyjmuje długość i szerokość działki kielicha oraz długość i szerokość płatka.
- Korzysta z pomiarów podanych w centymetrach.
- Wczytuje wytrenowany pipeline z pliku `iris_model.joblib`.
- Zwraca jeden z trzech gatunków: `setosa`, `versicolor` lub `virginica`.
- Wykonuje predykcję bez ponownego trenowania modelu w aplikacji.

## Technologie

- **Python** — kod treningu i aplikacji.
- **pandas** — przygotowanie danych wejściowych.
- **scikit-learn** — pipeline, skalowanie, klasyfikacja i ocena modelu.
- **joblib** — zapis i odczyt wytrenowanego pipeline.
- **Streamlit** — formularz i wyświetlanie wyniku.

Wersje bibliotek zapisano w `requirements.txt`.

## Pliki projektu

| Plik | Przeznaczenie |
|---|---|
| `app.py` | Formularz Streamlit, odczyt modelu i predykcja. |
| `train.ipynb` | Przygotowanie danych, trening, ocena i zapis pipeline. |
| `iris_model.joblib` | Zapisany pipeline: skalowanie oraz klasyfikator. |
| `requirements.txt` | Lista zależności ze środowiska projektu. |
| `README.md` | Opis projektu i instrukcja jego użycia. |

## Instalacja — Windows

Potrzebne są Python i Git. Poniższe polecenia wykonaj w terminalu, np. w PyCharm.

### 1. Pobierz repozytorium

```powershell
git clone https://github.com/PiotrWojtalewicz/Iris_class_app.git
cd Iris_class_app
```

Jeżeli projekt jest już na komputerze, przejdź do jego folderu.

### 2. Utwórz środowisko wirtualne

```powershell
python -m venv .venv
```

Jeżeli projekt ma już działające środowisko `.venv`, użyj istniejącego.

### 3. Zainstaluj zależności

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Polecenie wskazuje bezpośrednio interpreter środowiska, więc nie wymaga jego wcześniejszej aktywacji.

## Uruchomienie

Z folderu projektu wykonaj:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Otwórz w przeglądarce lokalny adres pokazany w terminalu, zwykle `http://localhost:8501`.

Plik `iris_model.joblib` musi znajdować się w folderze, z którego uruchamiasz polecenie. Model jest już w repozytorium, więc do korzystania z aplikacji nie trzeba uruchamiać notebooka.

Aby zatrzymać aplikację, naciśnij `Ctrl+C` w terminalu.

**Aktualna rzecz do poprawy:** w `app.py` tworzenie `new_data` znajduje się pod `if submitted:`, ale predykcja i wyświetlanie wyniku są poza tym warunkiem. Przy pierwszym otwarciu aplikacji może to spowodować `NameError`, ponieważ `new_data` jeszcze nie istnieje. Predykcję, mapowanie gatunku i `st.success(...)` należy również umieścić wewnątrz tego warunku. Docelowo wynik powinien pojawiać się dopiero po wysłaniu formularza.

## Jak korzystać?

1. Wpisz cztery pomiary kwiatu w centymetrach.
2. Kliknij **Rozpoznaj**.
3. Odczytaj przewidywany gatunek.

Kolejność cech przekazywanych do modelu:

| Cecha | Nazwa kolumny w danych |
|---|---|
| Długość działki kielicha | `sepal length (cm)` |
| Szerokość działki kielicha | `sepal width (cm)` |
| Długość płatka | `petal length (cm)` |
| Szerokość płatka | `petal width (cm)` |

## Dane i trening modelu

Projekt wykorzystuje zbiór Iris dostępny przez `sklearn.datasets.load_iris(as_frame=True)`. Zawiera on 150 przykładów, cztery cechy liczbowe i trzy klasy.

W notebooku:

1. Dane dzielone są na część treningową i testową w proporcji 80/20, z `stratify=y` i `random_state=42`.
2. Pipeline łączy `StandardScaler` oraz `LogisticRegression`.
3. Pipeline dopasowywany jest wyłącznie na danych treningowych.
4. Jakość oceniana jest na zbiorze testowym.
5. Cały pipeline zapisywany jest przez `joblib`.

Aby odtworzyć trening, otwórz `train.ipynb` w PyCharm lub Jupyter, wybierz interpreter projektu i uruchom komórki od góry do dołu. Ustaw folder roboczy na główny folder projektu, aby zapisany model trafił obok `app.py`. Ponowny trening nadpisze plik modelu.

## Wynik modelu

W zapisanym wyniku notebooka accuracy wynosi **93,33%**, czyli **28 poprawnych predykcji na 30 przykładów testowych**.

To wynik dla jednego podziału małego zbioru danych. Nie oznacza, że model będzie równie skuteczny dla dowolnych pomiarów wpisanych do formularza.

## Jak sprawdzić poprawność?

W notebooku zapisano poniższe wyniki wczytanego pipeline:

| Długość działki (cm) | Szerokość działki (cm) | Długość płatka (cm) | Szerokość płatka (cm) | Predykcja pipeline |
|---|---|---|---|---|
| 4.4 | 3.0 | 1.3 | 0.2 | setosa |
| 6.1 | 3.0 | 4.9 | 1.8 | virginica |
| 4.9 | 2.4 | 3.3 | 1.0 | versicolor |

Po poprawieniu obsługi przycisku wpisz te same wartości do formularza. Wyniki aplikacji powinny zgadzać się z tabelą. Następnie zatrzymaj aplikację, uruchom ją ponownie i sprawdź jeden z przykładów jeszcze raz.

Te przykłady sprawdzają zgodność aplikacji z modelem. Jakość modelu ocenia się osobno, porównując predykcje z prawdziwymi klasami na całym zbiorze testowym.

## Ograniczenia i dalszy rozwój

- Projekt działa lokalnie i nie ma jeszcze automatycznych testów, API ani monitoringu.
- Trening znajduje się w notebooku; planowane jest przeniesienie go do `train.py`.
- `requirements.txt` zawiera zależności całego środowiska, w tym narzędzia notebookowe i pakiet `pywinpty` związany z Windows. Instalacja na innych systemach wymaga dostosowania listy.
- Kolejne kroki to walidacja danych wejściowych, testy pytest, API, Docker, CI/CD oraz wdrożenie i monitoring.
