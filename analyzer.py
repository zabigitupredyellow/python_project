import os 


def File_Analyzer(filename):
    try:
        base_path = os.path .dirname(__file__)
        file_path = os.path.join(base_path,filename)
        with open(file_path, "r") as f:
            text = f.read().lower()

        words = text.split()
        word_count = len(words)
        char_count = len(text)
        total_line = text.count("\n") + 1

        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1

        most_used = max(freq, key=freq.get)
        report_path = os.path.join(base_path,"report.txt")
        with open(report_path, "w") as r:
            r.write(f"Words: {word_count}\n")
            r.write(f"Lines: {total_line}\n")
            r.write(f"Characters: {char_count}\n")
            r.write(f"Most used word: {most_used}\n")

        print("Report generated successfully")

    except FileNotFoundError:
        print("File Not Found")


File_Analyzer("sample.txt")
