# Bagian A. List
# Buat sebuah LIST kosong bernama myList. Tampilkan myList
myList = [] # membuat sebuah list kosong dengan nama myList
print(myList)

# Isi myList dengan elemen tertentu, lalu tampilkan
myList = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana', 'kiwi', 'apple', 'banana'] # mengisi myList dengan beberapa elemen buah
print(myList)

# Tambah elemen 'grape' dan 'strawberry' dengan append, lalu tampilkan
myList.append('grape') # method append untuk menambahkan elemen 'grape' ke dalam myList
myList.append('strawberry') # method append untuk menambahkan elemen 'strawberry' ke dalam myList
print(myList)

# Tambah elemen 'watermelon' dan 'jackfruit' dengan extend, lalu tampilkan
myList.extend(['watermelon', 'jackfruit']) # method extend untuk menambahkan elemen 'watermelon' dan 'jackfruit' ke dalam myList
print(myList)

# Tambah elemen 'avocado' pada posisi ketiga, lalu tampilkan
myList.insert(2, 'avocado') # method insert untuk menambahkan elemen 'avocado' pada posisi indeks 2 (posisi ketiga) dalam myList
print(myList)

# Tampilkan elemen satu demi satu dalam satu baris
for item in myList:
    print(item, end=' ')
print()  # untuk membuat baris baru setelah menampilkan elemen

# Tampilkan elemen ke-5
print(myList[4]) # karena indeks dimulai dari 0, elemen ke-5 berada pada indeks 4

# Tampilkan elemen dari 5 ke 8
print(myList[4:8]) # slicing untuk menampilkan elemen dari indeks 4 sampai 7

# Tampilkan elemen mulai 5
print(myList[4:]) # slicing untuk menampilkan elemen mulai dari indeks 4 sampai akhir

# Hitung jumlah elemen
print(len(myList))

# Pada posisi indeks berapa 'jackfruit'
index_jackfruit = myList.index('jackfruit') # method index untuk mencari indeks pertama dari elemen 'jackfruit' dalam myList
print(index_jackfruit)

# Hitung jumlah 'banana'
count_banana = myList.count('banana') # method count untuk menghitung jumlah kemunculan elemen 'banana' dalam myList
print(count_banana)

# Urutkan ascending
myList.sort() # method sort untuk mengurutkan elemen dalam myList secara ascending
print(myList)

# Urutkan descending
myList.sort(reverse=True) # method sort dengan parameter reverse=True untuk mengurutkan elemen dalam myList secara descending
print(myList)

# Hapus elemen ke-4 dengan del, lalu tampilkan
del myList[3] # statement del untuk menghapus elemen pada indeks 3 (elemen ke-4) dalam myList
print(myList)

# Hapus elemen 'pear' dengan remove, lalu tampilkan
myList.remove('pear') # method remove untuk menghapus elemen 'pear' dari myList
print(myList)


# Hapus elemen paling akhir dengan pop, lalu tampilkan
last_element = myList.pop() # method pop untuk menghapus dan mengembalikan elemen paling akhir dalam myList
print(last_element) # menampilkan elemen yang dihapus
print(myList) # menampilkan myList setelah elemen terakhir dihapus

# Kosongkan myList, lalu tampilkan
myList.clear() # method clear untuk mengosongkan semua elemen dalam myList
print(myList) # menampilkan myList setelah dikosongkan

# Bagian B. Tuple
# Buat tuple number lalu tampilkan
number = (1, 2, -5) # membuat sebuah tuple dengan nama number yang berisi tiga elemen yaitu 1, 2, dan -5
print(number)

# Buat tuple languages lalu tampilkan data Python
languages = ('Python', 'Swift', 'C++') # membuat sebuah tuple dengan nama languages yang berisi tiga elemen yaitu 'Python', 'Swift', dan 'C++'
print(languages[0]) # menampilkan elemen pertama dari tuple languages, yaitu 'Python'

# Uji languages[0] = 'Java', lalu jelaskan apa yang terjadi
#lenguages[0] = 'Java' # mencoba untuk mengubah elemen pertama dari tuple languages menjadi 'Java', namun ini akan menghasilkan error karena tuple bersifat immutable (tidak dapat diubah setelah dibuat). Dokumentasi python menjelaskan bahwa tuple tidak mendukung item assignment, sehingga kita tidak dapat mengubah elemen dalam tuple setelah tuple tersebut dibuat. Jika kita mencoba untuk melakukan assignment seperti ini, Python akan mengeluarkan TypeError yang menyatakan bahwa 'tuple' object does not support item assignment.
# print(lenguages)

# TUGAS STUDI KASUS
# 1) dan 2) Buat list myList dengan data berikut
# 1 Program mencari nilai terbesar tanpa fungsi max, pakai while dan if
mylist = [17, 11, 6.5, 42, 31, 65, 45, 70.5] # membuat sebuah list dengan nama mylist yang berisi beberapa elemen angka

# inisialiisasi
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list mylist
largest = mylist[0] # variabel largest diinisialisasi dengan elemen pertama dari mylist, yang akan digunakan untuk menyimpan nilai terbesar yang ditemukan selama iterasi

while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari panjang list mylist
    current = mylist[i] # variabel current menyimpan elemen saat ini yang sedang diperiksa dalam list mylist
    if current > largest: # kondisi untuk memeriksa apakah nilai current lebih besar dari nilai largest yang saat ini disimpan
        largest = current # jika kondisi terpenuhi, maka nilai largest diperbarui dengan nilai current
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
print("Nilai terbesar dalam mylist adalah:", largest) # menampilkan nilai terbesar yang ditemukan dalam list mylist setelah iterasi selesai

# 2) Program mencari nilai terkecil tanpa fungsi min
mylist = [17, 11, 6.5, 42, 31, 65, 45, 70.5] # membuat sebuah list dengan nama mylist yang berisi beberapa elemen angka
# inisialisasi
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list mylist
smallest = mylist[0] # variabel smallest diinisialisasi dengan elemen pertama dari mylist, yang akan digunakan untuk menyimpan nilai terkecil yang ditemukan selama iterasi
while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari panjang list mylist
    current = mylist[i] # variabel current menyimpan elemen saat ini yang sedang diperiksa dalam list mylist
    if current < smallest: # kondisi untuk memeriksa apakah nilai current lebih kecil dari nilai smallest yang saat ini disimpan
        smallest = current # jika kondisi terpenuhi, maka nilai smallest diperbarui dengan nilai current
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
print("Nilai terkecil dalam mylist adalah:", smallest) # menampilkan nilai terkecil yang ditemukan dalam list mylist setelah iterasi selesai

# 3) Program mencari rerata elemen
mylist = [17, 11, 6.5, 42, 31, 65, 45, 70.5] # membuat sebuah list dengan nama mylist yang berisi beberapa elemen angka

# hitung jumlah total elemen dalam mylist
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list mylist
total = 0 # variabel total diinisialisasi dengan nilai 0, yang akan digunakan untuk menyimpan jumlah total dari elemen-elemen dalam mylist
while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari panjang list mylist
    total += mylist[i] # menambahkan nilai elemen saat ini (mylist[i]) ke variabel total
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
    
count = len(mylist) # variabel count menyimpan jumlah elemen dalam mylist menggunakan fungsi len()
average = total / count # variabel average dihitung dengan membagi total dengan count untuk mendapatkan nilai rata-rata
print("Rerata elemen dalam mylist adalah:", average) # menampilkan nilai rata-rata dari elemen-elemen dalam mylist

# Perbaiki program supaya tampilan sesuai contoh

# Diketahui suatu list:
# 110 17 11 6.5 -42 31 65 45 0.5
# Angka terkecil adalah -42
# Angka terbesar adalah 110
# Rerata elemen list adalah 27.11

mylist = [110, 17, 11, 6.5, -42, 31, 65, 45, 0.5] # membuat sebuah list dengan nama mylist yang berisi beberapa elemen angka    

# menampilkan List seperti diketahui
print("Diketahui suatu list:")
for value in mylist: # loop for untuk iterasi melalui setiap elemen dalam mylist dan menampilkan nilai-nilai tersebut
    print(value, end=' ') # end=' ' digunakan untuk menampilkan elemen-elemen dalam satu baris dengan spasi sebagai pemisah
print() # untuk membuat baris baru setelah menampilkan elemen

# mencari angka terkecil
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list mylist
smallest = mylist[0] # variabel smallest diinisialisasi dengan elemen pertama dari mylist, yang akan digunakan untuk menyimpan nilai terkecil yang ditemukan selama iterasi
while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari panjang list mylist
    current = mylist[i] # variabel current menyimpan elemen saat ini yang sedang diperiksa dalam list mylist
    if current < smallest: # kondisi untuk memeriksa apakah nilai current lebih kecil dari nilai smallest yang saat ini disimpan
        smallest = current # jika kondisi terpenuhi, maka nilai smallest diperbarui dengan nilai current
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
    
# mencari angka terbesar
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list mylist
largest = mylist[0] # variabel largest diinisialisasi dengan elemen pertama dari mylist, yang akan digunakan untuk menyimpan nilai terbesar yang ditemukan selama iterasi
while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari panjang list mylist
    current = mylist[i] # variabel current menyimpan elemen saat ini yang sedang diperiksa dalam list mylist
    if current > largest: # kondisi untuk memeriksa apakah nilai current lebih besar dari nilai largest yang saat ini disimpan
        largest = current # jika kondisi terpenuhi, maka nilai largest diperbarui dengan nilai current
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
    
# mencari rerata elemen
i = 0 # variabel i digunakan sebagai indeks untuk mengakses elemen dalam list my
total = 0.0 # variabel total diinisialisasi dengan nilai 0, yang akan digunakan untuk menyimpan jumlah total dari elemen-elemen dalam mylist
while i < len(mylist): # loop while yang akan terus berjalan selama nilai i kurang dari
    total += mylist[i] # menambahkan nilai elemen saat ini (mylist[i]) ke variabel total
    i += 1 # increment nilai i untuk melanjutkan ke elemen berikutnya dalam list mylist
count = len(mylist) # variabel count menyimpan jumlah elemen dalam mylist menggunakan fungsi len()
average = total / count # variabel average dihitung dengan membagi total dengan count untuk mendapatkan

# menampilkan hasil
print("Angka terkecil adalah", smallest) # menampilkan angka terkecil yang ditemukan dalam mylist
print("Angka terbesar adalah", largest) # menampilkan angka terbesar yang ditemukan dalam mylist
# tampilkan rerata elemen list dengan format dua angka di belakang koma
print("Rerata elemen list adalah", f"{average:.2f}") # menampilkan nilai rata-rata dari elemen-elemen dalam mylist dengan format dua angka di belakang koma menggunakan method format()