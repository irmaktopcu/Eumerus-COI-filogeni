# *Eumerus* Tür Grupları ve COI Filogenisi

**Proje yürütücüsü:** Irmak Şevval Topçu  
**Yardımcı:** Alperen Göçmen

> **Araştırma odağı:** *Eumerus* cinsinde morfoloji temelli tür gruplarının mitokondriyal COI ağacındaki karşılığını, erişim numarası ve örnekleme denetimleriyle birlikte değerlendirmek.

## Araştırma sorusu

Morfolojik karakterlerle tanımlanmış *Eumerus* tür grupları, kamuya açık COI dizilerinden elde edilen filogenetik ağaçta monofiletik kladlar oluşturuyor mu? Hangi gruplar destekleniyor, hangileri farklı dallara dağılıyor ve sonuçların güven sınırları neler?

Bu depo, 92 taksonluk güncellenmiş COI veri kümesini, MEGA12 maksimum olabilirlik ağacını ve grup bazında değerlendirmeyi bir araya getirir. Sonuçlar örneklenen taksonlar ve tek bir mitokondriyal lokusla sınırlıdır.

## Literatürdeki yeri

*Eumerus* için küresel kapsamlı ve tür grubu etiketli bir COI çalışması 2025'te yayımlanmıştır. Bu nedenle burada “ilk küresel COI ağacı” ya da “morfolojik grupları COI ile ilk kez sınama” iddiası yoktur. Projenin olası katkısı, 2025 çalışmasıyla erişim numarası düzeyinde karşılaştırılmış, güncellenmiş ve seçim/dışlama kararları denetlenebilir bir yeniden değerlendirme sunmaktır. Özgünlük ve yayın değeri, doğrudan karşılaştırma ve ek analizler tamamlanmadan kesinleşmiş sayılmaz.

## Veri ve analiz özeti

| Bileşen | Bu depodaki çalışma |
|---|---|
| Gen bölgesi | Mitokondriyal COI, 5′ bölgesi |
| Örnekleme | 92 dizi / 92 takson; takson başına tek temsilci hedefi |
| Ortak pencere | PV800295.1 referansının 51–600. konumlarına eşlenen 550 hizalama sütunu |
| Ağaç yöntemi | Maksimum olabilirlik, MEGA12 |
| Model ve destek | GTR + G + I; 5 gamma kategorisi; 1.000 bootstrap tekrarı |
| MEGA altyazısındaki uzunluk | 549 analiz konumu |
| Temel çıktılar | [Grup değerlendirme tablosu](results/tables/eumerus_92_group_reassessment.csv) ve [ML ağaç PDF'i](results/trees/eumerus_92_maximum_likelihood.pdf) |

Hizalama dosyasında 550 sütun, MEGA altyazısında 549 analiz konumu raporlanıyor. Farkın hangi konumdan kaynaklandığı, nihai MEGA hizalaması dışa aktarılıp incelenmeden çözülmüş kabul edilmemelidir.

## İlk değerlendirme

- Örneklenen küçük **basalis, clavatus ve pulchellus** grupları kendi içlerinde kardeş çiftler oluşturuyor; destek değerleri ve eksik örnekleme birlikte yorumlanmalı.
- **Ornatus** ve **strigatus** örnekleri ağaçta birden fazla dala dağılıyor.
- **Tricolor** için çok sayıda takson örneklenmiş olsa da bazı türler eksik ve derin bağlantıların desteği zayıf; tam grubun monofilisi gösterilmiş değil.
- **Excisus/torsicus** tek taksonla temsil edildiğinden monofili sınanamıyor.

Bu özet nihai bir taksonomik karar değildir. Takson bazında örnekleme, bootstrap ve yorumlar [CSV tablosunda](results/tables/eumerus_92_group_reassessment.csv); kapsamlı değerlendirme ise [raporda](results/reports/eumerus_92_literature_and_monophyly_assessment.docx) bulunur.

## Depo yapısı

```text
data/raw/          NCBI kayıt anlık görüntüsü ve kaynak metadata
data/processed/    ortak pencere, 71 temsilci ve 92 takson FASTA dosyaları
data/metadata/     kalite, temsilci seçimi, erişim numarası ve grup eşleştirmeleri
docs/              yöntem, veri sözlüğü, literatür, sınırlılıklar ve sonraki adımlar
results/trees/     MEGA projesi, ML ağaç PDF'i ve analiz altyazısı
results/tables/    makinece okunabilir grup değerlendirmesi
results/reports/   ayrıntılı değerlendirme raporu
src/               veri yapısı doğrulama aracı
```

## Hızlı doğrulama

Python 3.10+ ve Biopython gerekir. Depo kökünde:

```bash
python -m pip install -e .
eumerus-coi validate --verbose
```

Doğrulama FASTA kayıt sayılarını, yinelenen erişim numaralarını, hizalama uzunluklarını ve ek veri denetim tablosunu kontrol eder. MEGA ağacını yeniden oluşturmaz veya bootstrap değerlerini bağımsız doğrulamaz.

## Yayına hazırlık için kalan işler

Bu depo düzenli bir analiz ve veri paylaşım taslağıdır; çalışma henüz tamamlanmış, bütünüyle yeniden üretilebilir bir makale analizi değildir. Yayın öncesinde:

1. MEGA'dan kullanılan son hizalamayı, Newick ağacını ve analiz ayarlarını dışa aktarın; 92 uç etiketini erişim numaralarıyla karşılaştırın.
2. 550 sütun / 549 konum farkını, köklendirme ve dış grup kararını açıklığa kavuşturun.
3. Örnekleme, erişim numaraları, dışlanan kayıtlar ve bulguları 2025 çalışmasıyla takson takson karşılaştırın.
4. Grup monofilisini tam/eksik örnekleme ayrımını gözeterek ve alternatif temsilci/veri seçimleriyle sınayın.
5. GenBank kayıtlarını ve morfolojik grup atamalarını uzman denetiminden geçirin.

Adımlar ve yöntem sınırları [sonraki işler](docs/NEXT_STEPS.md), [tekrarlanabilirlik notu](docs/REPRODUCIBILITY.md) ve [yöntem belgesinde](docs/METHODS.md) ayrıntılıdır.

## Kaynak gösterme ve veri kullanımı

Temel literatür ve GenBank kaynakları [kaynakçada](docs/REFERENCES.md) listelenmiştir. Ham ve işlenmiş diziler özgün GenBank erişim numaralarıyla korunmuştur; bu depo üçüncü taraf dizi verilerine yeni lisans vermez. MIT lisansı yalnızca özgün kod için geçerlidir. Dosya açıklamaları için [veri sözlüğüne](docs/DATA_DICTIONARY.md), veri kökeni için [provenans notuna](DATA_PROVENANCE.md) bakın.
