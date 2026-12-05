"""Write one original Indonesian short story to /output/entry.txt.

The story is embedded as a constant below. The program is fully
deterministic: it writes the same bytes on every run.
"""

import os

STORY = (
    "Setiap malam, Bayu melempar jalanya ke laut, bukan untuk ikan, "
    "melainkan untuk suara. Di kampung panggungnya, jala itu pulang "
    "membawa denting panci ibu, tawa anak-anak, bahkan lagu radio yang "
    "tenggelam tahun lalu. Tetangga menukar suara itu dengan beras dan "
    "rokok. Suatu malam jala terasa berat seperti menarik jangkar. Bayu "
    "menarik sekuat tenaga, dan yang muncul bukan suara, melainkan "
    "keheningan: sepotong laut yang diam, hitam, dan dingin. Tangan Bayu "
    "gemetar; tali jala hampir terlepas dari genggamannya. Di dalam "
    "diam itu ia mendengar namanya dipanggil, suara ayahnya, yang hilang "
    "di badai sepuluh tahun lalu. \"Pulang,\" kata suara itu. Bayu menatap "
    "jala di tangannya, lalu melemparkan kembali jala itu ke laut, beserta "
    "semua suara yang ia kumpulkan, termasuk denting panci ibu, suara "
    "yang paling sering ia putar ulang. Pagi harinya, untuk pertama "
    "kali, ia mendayung pulang dengan tangan kosong, dan tersenyum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
