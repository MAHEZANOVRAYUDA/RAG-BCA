import csv
import os

new_data = [
    # Sejarah Tambahan
    ["Tahun berapa BCA mulai mengimplementasikan sistem online untuk seluruh kantor cabang?", "Pada tahun 1990, BCA mengembangkan sistem informasi alternatif dan menjadikan seluruh cabang online."],
    ["Kapan BCA meresmikan berdirinya anak perusahaan BCA Finance?", "BCA Finance (sebelumnya Central Sari Metropolitan Leasing Corporation) didirikan tahun 1981, fokus pada pembiayaan kendaraan."],
    ["Pada tahun berapa BCA meluncurkan produk e-money Flazz?", "BCA meluncurkan kartu prabayar Flazz pada tahun 2007."],
    ["Kapan BCA mulai memperkenalkan layanan mobile banking BCA mobile?", "BCA mobile diluncurkan sekitar tahun 2011, memudahkan transaksi menggunakan smartphone."],
    ["Tahun berapa BCA mendirikan BCA Syariah?", "BCA mengakuisisi Bank UIB pada 2009 dan meresmikannya menjadi BCA Syariah pada tahun 2010."],

    # Layanan Digital dan Aplikasi
    ["Apa fungsi utama dari fitur Bagi-Bagi di BCA mobile?", "Fitur Bagi-Bagi memungkinkan nasabah mengirimkan uang dalam jumlah yang sama atau acak ke banyak penerima secara bersamaan."],
    ["Bagaimana cara melakukan Tarik Tunai Tanpa Kartu di ATM BCA?", "Gunakan menu Cardless di BCA mobile atau myBCA, pilih Tarik Tunai, dan masukkan kode transaksi yang didapat ke mesin ATM."],
    ["Apa perbedaan myBCA dengan BCA mobile?", "myBCA adalah platform digital banking single user ID yang bisa diakses via web maupun aplikasi, menggabungkan seluruh informasi portofolio rekening BCA dalam satu akun."],
    ["Apa itu Welma di dalam aplikasi myBCA?", "Welma adalah fitur investasi (Wealth Management) di myBCA untuk nasabah yang ingin membeli reksa dana, obligasi (SBN), dan asuransi."],
    ["Berapa limit transfer harian antar rekening BCA menggunakan BCA mobile?", "Limit transfer BCA mobile bergantung pada jenis kartu ATM (Blue, Gold, atau Platinum), mulai dari Rp 100 juta hingga Rp 300 juta per hari."],

    # Produk Kredit dan Asuransi
    ["Apa itu KPR BCA Fix & Cap?", "Program KPR BCA dengan bunga tetap pada tahun-tahun awal (Fix), kemudian dibatasi maksimal kenaikannya (Cap) di tahun berikutnya, sebelum berubah menjadi bunga floating."],
    ["Apa yang dimaksud dengan KSM BCA?", "Kredit Sepeda Motor (KSM) BCA adalah fasilitas pembiayaan khusus untuk pembelian motor baru maupun bekas melalui BCA Multi Finance."],
    ["Apa jenis asuransi proteksi jiwa yang ditawarkan melalui BCA?", "BCA bekerja sama dengan AIA Financial menyediakan berbagai produk bancassurance seperti Maxi Protection, Proviso, dan lainnya."],

    # Kartu Kredit BCA
    ["Apa perbedaan BCA Card dengan Visa atau Mastercard?", "BCA Card adalah jaringan kartu lokal dari BCA dengan biaya tahunan rendah atau gratis, namun penggunaannya utamanya di merchant dalam negeri berlogo BCA Card."],
    ["Sebutkan contoh kartu kredit premium yang dikeluarkan oleh BCA?", "BCA Visa Infinite, BCA Mastercard World, dan BCA American Express Platinum."],
    ["Berapa bunga bulanan untuk transaksi retail menggunakan Kartu Kredit BCA saat ini?", "Mayoritas bank di Indonesia menetapkan suku bunga sekitar 1.75% per bulan, sesuai aturan Bank Indonesia."],

    # CSR & Lain-lain
    ["Apa itu 'Desa Wisata Binaan BCA'?", "Program CSR Bakti BCA yang memberdayakan komunitas desa, seperti Desa Wisata Pentingsari dan Desa Wisata Wae Rebo, untuk meningkatkan potensi pariwisata lokal."],
    ["Di mana biasanya BCA menyelenggarakan pameran suku bunga murah untuk mobil, motor, dan rumah?", "Pada ajang tahunan yang disebut BCA Expo atau BCA Expoversary (saat merayakan hari jadi BCA)."],
    ["Siapa Presiden Direktur pertama BCA saat didirikan?", "Presiden Direktur pertama tidak selalu terekspos, namun tokoh yang membesarkannya sejak awal bersama Sudono Salim adalah Mochtar Riady, lalu dilanjutkan eksekutif lainnya."],
    ["Kapan BCA merayakan hari ulang tahun (HUT) perusahaan setiap tahunnya?", "Pada tanggal 21 Februari."],

    # Investasi & Deposito
    ["Apa itu Deposito Berjangka BCA?", "Simpanan dengan tenor tetap (1, 3, 6, atau 12 bulan) yang memberikan suku bunga lebih tinggi dibanding tabungan biasa, dengan nominal penempatan minimum Rp 8.000.000."],
    ["Apa yang dimaksud dengan e-Deposito BCA?", "Fasilitas pembukaan, pencairan, dan pengelolaan deposito secara online langsung dari aplikasi myBCA atau KlikBCA."],
    ["Berapa limit saldo minimal di Tahapan BCA?", "Saat ini saldo ditahan minimum untuk Tahapan BCA adalah sekitar Rp 50.000."],
    ["Apakah rekening BCA bisa ditutup secara otomatis?", "Ya, jika saldo Rp 0 dan tidak ada transaksi selama 3 hingga 6 bulan berturut-turut, rekening dapat tertutup pasif secara otomatis."],

    # Customer Service
    ["Berapa nomor call center resmi Halo BCA?", "Nomor telepon resmi Halo BCA adalah 1500888 (tanpa kode area)."],
    ["Bagaimana cara menghubungi Halo BCA dengan bebas pulsa?", "Nasabah bisa menggunakan aplikasi haloBCA (via VoIP), atau melalui Whatsapp resmi Bank BCA di nomor +628111500998."],

    # Keamanan Bertransaksi
    ["Apa itu teknologi 3D Secure pada Kartu Kredit BCA?", "Sistem keamanan untuk transaksi online (e-commerce) yang mengirimkan kode OTP ke nomor handphone nasabah sebagai konfirmasi."],
    ["Bagaimana tips menghindari penipuan mengatasnamakan BCA?", "Jangan pernah membagikan OTP, PIN, CVV, dan kadaluarsa kartu ATM/Kredit kepada siapapun. BCA tidak pernah meminta data tersebut."],

    # Subsidiaries (Anak Perusahaan)
    ["Apa fokus layanan dari BCA Sekuritas?", "Anak perusahaan BCA yang melayani jasa perantara perdagangan efek (broker saham) dan penjamin emisi efek bagi individu dan korporasi."],
    ["Apa peran BCA Life dalam ekosistem BCA?", "Menyediakan layanan asuransi jiwa bagi para nasabah BCA."],
    ["Apa fungsi dari BCA Finance?", "Menyediakan pembiayaan untuk kendaraan bermotor roda empat (mobil baru dan bekas)."],

    # Reward BCA
    ["Apa itu Reward BCA?", "Poin hadiah yang didapatkan setiap kali nasabah berbelanja menggunakan Kartu Kredit BCA, yang dapat ditukar sebagai potongan diskon di berbagai merchant yang bekerja sama."],

    # Jaringan ATM BCA
    ["Apa perbedaan ATM Tarik Tunai BCA dengan ATM Setor Tarik (CRM)?", "ATM Tunai hanya bisa menarik uang, sedangkan CRM (Cash Recycle Machine) bisa digunakan untuk menarik sekaligus menyetorkan uang kertas ke rekening BCA secara realtime 24 jam."],

    # Merchant BCA
    ["Apa itu mesin EDC BCA?", "Mesin gesek (Electronic Data Capture) milik BCA yang terdapat di kasir toko untuk menerima pembayaran menggunakan Kartu Debit, Kartu Kredit, Flazz, maupun QRIS."],
    ["Apakah EDC BCA bisa digunakan untuk kartu bank lain?", "Bisa, asalkan masuk ke dalam jaringan GPN (Gerbang Pembayaran Nasional), Visa, Mastercard, JCB, atau UnionPay (tergantung logo di mesin dan kartu)."],

    # QRIS
    ["Bagaimana cara bayar menggunakan QRIS di aplikasi BCA mobile?", "Buka fitur m-BCA, pilih icon QRIS di bagian bawah layar tengah, lalu scan barcode QRIS yang di merchant, masukkan nominal (bila belum ada), dan konfirmasi dengan PIN m-BCA."],

    # Program Undian/Hadiah
    ["Apa nama program undian berhadiah besar untuk nasabah tabungan BCA di masa lalu?", "Gebyar Tahapan BCA."],
    
    # Valuta Asing
    ["Apa itu BCA Dollar?", "Produk tabungan BCA dalam mata uang asing (khususnya USD dan SGD) yang memudahkan nasabah untuk investasi atau transaksi di luar negeri."],
    
    # Layanan Perorangan 
    ["Apa perbedaan limit Sakuku biasa dan Sakuku Plus?", "Sakuku biasa limit saldonya lebih kecil, sedangkan Sakuku Plus (setelah mengaktivasi fiturnya) memiliki limit saldo yang lebih besar hingga Rp 20 juta."]
]

csv_file = r'E:\PROJECT AI\RAG_TIDB\data_knowledge.csv'

with open(csv_file, mode='a', newline='', encoding='utf-8') as file:
    writer = csv.writer(file, quoting=csv.QUOTE_MINIMAL)
    for row in new_data:
         writer.writerow(row)

print("Berhasil menambahkan 39 baris pengetahuan baru ke data_knowledge.csv!")
