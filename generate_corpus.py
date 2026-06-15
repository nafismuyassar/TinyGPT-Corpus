paragraph = """
Artificial intelligence adalah teknologi yang memungkinkan komputer meniru kecerdasan manusia. Teknologi ini digunakan dalam berbagai bidang seperti kesehatan, pendidikan, industri, dan transportasi. Machine learning merupakan cabang dari artificial intelligence yang memungkinkan sistem belajar dari data tanpa diprogram secara eksplisit. Data menjadi komponen penting dalam pengembangan sistem kecerdasan buatan karena kualitas model sangat bergantung pada kualitas data yang digunakan.

Perkembangan teknologi informasi telah mengubah cara manusia bekerja dan berkomunikasi. Organisasi menggunakan sistem informasi untuk meningkatkan efisiensi operasional dan mendukung pengambilan keputusan. Penggunaan cloud computing memungkinkan perusahaan mengakses sumber daya komputasi secara fleksibel dan hemat biaya.

Cyber security menjadi aspek penting dalam era digital. Ancaman keamanan seperti malware, phishing, dan ransomware dapat menyebabkan kerugian besar bagi organisasi. Oleh karena itu, penerapan kebijakan keamanan dan penggunaan teknologi enkripsi menjadi langkah penting dalam melindungi data dan sistem informasi.

Software engineering merupakan disiplin ilmu yang mempelajari metode pengembangan perangkat lunak secara sistematis. Proses pengembangan perangkat lunak melibatkan analisis kebutuhan, perancangan sistem, implementasi, pengujian, dan pemeliharaan.

Internet of Things menghubungkan berbagai perangkat melalui jaringan internet. Sensor dan perangkat pintar dapat mengumpulkan data secara real time untuk mendukung berbagai kebutuhan seperti smart home, smart city, dan smart industry.
"""

corpus = ""

while len(corpus.split()) < 2600:
    corpus += paragraph + "\n"

with open("corpus.txt", "w", encoding="utf-8") as f:
    f.write(corpus)

print("Corpus berhasil dibuat")
print("Jumlah kata:", len(corpus.split()))