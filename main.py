import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QTextEdit
)

from primer_module import calculate_tm_advanced  # yeni modülümüzü içeri aktarıyoruz

class PrimerChecker(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Primer Kontrol ve Tm Hesaplama")
        self.setGeometry(300, 300, 600, 400)

        layout = QVBoxLayout()

        self.dna_input = QLineEdit()
        self.dna_input.setPlaceholderText("DNA dizisini girin (5' → 3')")
        layout.addWidget(self.dna_input)

        self.fwd_input = QLineEdit()
        self.fwd_input.setPlaceholderText("Forward Primer (5' → 3')")
        layout.addWidget(self.fwd_input)

        self.rev_input = QLineEdit()
        self.rev_input.setPlaceholderText("Reverse Primer (5' → 3')")
        layout.addWidget(self.rev_input)

        self.btn = QPushButton("Kontrol Et 🔍")
        self.btn.clicked.connect(self.check_primers)
        layout.addWidget(self.btn)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def check_primers(self):
        dna = self.dna_input.text().upper()
        fwd = self.fwd_input.text().upper()
        rev = reverse_complement(self.rev_input.text())

        out = ""

        # Forward eşleşme
        fwd_pos = find_match(dna, fwd)
        if fwd_pos is not None:
            out += f"✅ Forward primer eşleşti: Pozisyon {fwd_pos}\n"
        else:
            out += "❌ Forward primer eşleşmedi.\n"

        # Reverse eşleşme
        rev_pos = find_match(dna, rev)
        if rev_pos is not None:
            out += f"✅ Reverse primer (RC) eşleşti: Pozisyon {rev_pos}\n"
        else:
            out += "❌ Reverse primer eşleşmedi.\n"

        # Tm hesapla (İleri Düzey)
        fwd_tm = calculate_tm_advanced(fwd)  # Gelişmiş Tm hesaplaması
        rev_tm = calculate_tm_advanced(rev)
        
        out += f"\n🔬 Forward Primer Tm: {fwd_tm:.2f}°C (Gelişmiş hesaplama)\n"
        out += f"🔬 Reverse Primer Tm: {rev_tm:.2f}°C (Gelişmiş hesaplama)\n"

        self.result.setText(out)
