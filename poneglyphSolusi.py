# Nama  : Muhammad Iman Sasongko
# NIM   : 24060123140171
# Kelas : ASA D

#fungsi vigenere cipher sebagai mengacak plaintext serta mengecek 
# atau memverifikasi apakah cipher dari ketiga algortima (BF, DnC, AF) sudah benar
def vigenere_enkripsi(p,k):
    teks = ""
    hasilCipher = ""
    keyKapital = k.upper()
    panjangKey = len(k)

    for i in range(len(p)):
        karakter = p[i]
        if karakter.isalpha():
            teks = teks+karakter.upper()
    
    for i in range(len(teks)):
        huruf_p = teks[i]
        huruf_k = keyKapital[i% panjangKey]
        nilai_p = ord(huruf_p) - 65 #membuat huruf a menjadi 0 dan b menjadi 1 dst
        nilai_k = ord(huruf_k) - 65
        nilai_cipher = (nilai_p+nilai_k)%26
        huruf_hasil = chr(nilai_cipher+65)
        hasilCipher = hasilCipher+huruf_hasil
    
    return hasilCipher

def vigenere_dekripsi(c,k):
    hasilPlain = ""
    keyKapital = k.upper()
    panjangKey = len(k)
    for i in range(len(c)):
        huruf_c = c[i]
        huruf_k = keyKapital[i% panjangKey]
        nilai_c = ord(huruf_c)-65
        nilai_k = ord(huruf_k)-65 
        nilai_plain = (nilai_c-nilai_k+26) %26
        huruf_hasil = chr(nilai_plain+65)
        hasilPlain = hasilPlain +huruf_hasil
    
    return hasilPlain


abjad = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# =========================================================================================
#algoritma brute force untuk mengetahui seberapa efisien  menyelesaikan kasus pesan rahasia 
# =========================================================================================
def bruteForces(ciphertext, maxLen):
    sumPercobaan = 0
    for panjang in range(1, maxLen+ 1):
        listTebakan = [""]
        for i in range(panjang):
            temp = []
            for tebakan in listTebakan:
                for huruf in abjad:
                    temp.append(tebakan+huruf)
            listTebakan = temp

        for key in listTebakan:
            sumPercobaan = sumPercobaan+1
            hasil = vigenere_dekripsi(ciphertext, key)
            if "KINGDOM" in hasil and "CENTURY" in hasil:
                print(f"kunci ditemukan, kucinya adalah {key}") 
                print(f"total percobaan yang dilakukan {sumPercobaan} kali")
                return key
# =================================================================================================
#algoritma decrease and conquer untuk mengetahui seberapa efisien menyelesaikan kasus pesan rahasia 
# =================================================================================================
def DnC(c,hint):
    findKey = ""
    sumPercobaan = 0
    for i in range(len(hint)):
        sumPercobaan +=1
        huruf_c = c[i]
        huruf_p = hint[i]
        nilai_c = ord(huruf_c)-65
        nilai_p = ord(huruf_p)-65
        nilai_k = (nilai_c - nilai_p+26)%26
        huruf_kunci = chr(nilai_k+ 65)
        findKey += huruf_kunci

    hasil = vigenere_dekripsi(c,findKey)
    print(f"kunci ditemukan: {findKey}")
    print(f"hasil dekripsi: {hasil[:50]}")
    print(f"total percobaan: {sumPercobaan}")


    return findKey

# ===============================================================================================
#algoritma analisis frekuensi untuk mengetahui seberapa efisien menyelesaikan kasus pesan rahasia 
# ===============================================================================================
def afrekuensi(c,lenKey):
    findkey = ""
    sumPercobaan = 0
    for i in range(lenKey):
        kolom = ""
        for j in range(i, len(c), lenKey):
            sumPercobaan = sumPercobaan+1
            kolom = kolom+c[j]
        
        frekuensi = [0]*26
        for huruf in kolom:
            sumPercobaan = sumPercobaan+1
            ihuruf = ord(huruf)-65
            frekuensi[ihuruf] = frekuensi[ihuruf]+1
        
        maxMuncul = 0
        indeksModus = 0
        for k in range(26):
            if frekuensi[k]> maxMuncul:
                maxMuncul = frekuensi[k]
                indeksModus = k
        
        nilai_k = (indeksModus-4+26)%26
        huruf_kunci = chr(nilai_k+65)
        findkey = findkey+huruf_kunci
    
    print(f"kunci ditemukan: {findkey}")
    print(f"total percobaan {sumPercobaan} ")

    return findkey
    



#test 
plaintext = "IN THE ERA ERASED FROM THE WORLD'S RECORDS THERE STOOD A KINGDOM THAT CARRIED KNOWLEDGE AND FREEDOM WHEN TWENTY KINGDOMS UNITED TO BRING IT DOWN THE TRUTH WAS BURIED WITH THE LOST CENTURY THOSE WHO INHERITED THE WILL OF THE PAST CARVED THIS HISTORY INTO STONE SO IT COULD NEVER BE DESTROYED FOLLOW THE TRAIL OF THESE STONES AND UNITE THE FRAGMENTS OF THE STORY AT THE END OF THE JOURNEY THE VEIL OF THE VOID CENTURY SHALL BE LIFTED AND THE TRUE FACE OF THE WORLD SHALL BE REVEALED"

key= "JOY"
hasil_enkripsi = vigenere_enkripsi(plaintext, key)
print("hasil enkripsi poneglyph\n")
print(hasil_enkripsi)
print("\npanjang karakter:", len(hasil_enkripsi))

print("\n=============================================")
print("test untuk DECREASE & CONQUER (DNC)")
hint = "INTHEE"
kunci_dnc = DnC(hasil_enkripsi, hint)
print("test untuk ANALISIS FREKUENSI (AF)")
kunci_af = afrekuensi(hasil_enkripsi, 6)
print("test untuk BRUTE FORCE (BF)")
kunci_bf = bruteForces(hasil_enkripsi, 3)
