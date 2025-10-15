#1
def konversi_suhu(value, suhu):
    if suhu == 'c':
        # mengonversi celsius ke fahrenheit
        return (value * 9/5) + 32
    elif suhu == 'f':
        # mengonversi fahrenheit ke celcius
        return (value - 32) * 5/9
    else:
        raise ValueError("suhu tidak valid. gunakan" \
        " 'c' untuk celcius atau 'f' untuk fahrenheit.")
    print(konversi_suhu(200, 'c'))
    print(konversi_suhu(38, 'f'))


    #2
    luas_lingkaran = lambda jari_jari: 3.14 * (jari_jari ** 2)

    n = float(input("masukan nilai jari-jari lingkaran: "))

    print("luas lingkaran dengan jari-jari", n, "adalah:",
          luas_lingkaran(n))