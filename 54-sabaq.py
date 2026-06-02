print("Neler alasiz?")


sut_summasi = 7000
nan_summasi = 4000
mayek_summasi= 1500

nan_sani= int(input("Nan neshe dana alasiz? "))
sut_sani= int(input("Sut neshe litr alasiz? "))
mayek_sani= int(input("Mayek neshe dana alasiz? "))

nan_jami = nan_sani * nan_summasi
sut_jami = sut_sani * sut_summasi
mayek_jami = mayek_sani * mayek_summasi

ulwma_summa = nan_jami + sut_jami + mayek_jami

print("Sizden uluwma summa:", ulwma_summa, "sum boldi.")

print("Skidka")

baha = 150000
print("10% skidka menen:", int(baha * 0.90), "sum")
print("12% skidka menen:", int(baha * 0.88), "sum")
print("13% skidka menen:", int(baha * 0.87), "sum")