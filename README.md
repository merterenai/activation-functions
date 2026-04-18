Aktivasyon Fonksiyonları
Bu repo, derin öğrenmede en sık kullanılan aktivasyon fonksiyonlarının saf Python ile sade implementasyonlarını içerir. Amaç bir kütüphane sunmak değil; her fonksiyonun matematiksel tanımını kodda doğrudan görünür kılarak nasıl çalıştıklarını anlaşılır hâle getirmektir.

Aktivasyon Fonksiyonu Nedir?
Bir sinir ağının her nöronu, gelen girdileri ağırlıklarla çarpıp toplar ve elde edilen değeri bir aktivasyon fonksiyonundan geçirir. Bu adım olmazsa ağ, kaç katman eklerseniz ekleyin, sonuçta yalnızca doğrusal bir dönüşüm üretir; karmaşık örüntüleri öğrenemez. Aktivasyon fonksiyonları, ağa doğrusal olmayan davranışı (non-linearity) kazandıran bileşenlerdir.

İçerikteki Fonksiyonlar
Bu reposunda aşağıdaki yedi aktivasyon fonksiyonu bulunur:

Tanh — Çıktıyı [-1, 1] aralığına sıkıştırır, sıfır merkezlidir.
ReLU — Negatifleri sıfırlar, pozitifleri olduğu gibi geçirir; modern derin öğrenmenin standardıdır.
Leaky ReLU — ReLU'nun "ölü nöron" sorununa karşı negatif tarafa küçük bir eğim bırakır.
Sigmoid — Çıktıyı [0, 1] aralığına çeker, ikili sınıflandırma çıktı katmanlarında kullanılır.
Swish (SiLU) — x · sigmoid(x) formülüyle yumuşak bir geçiş sunar; difüzyon modellerinde tercih edilir.
GELU — Olasılıksal süzgeçleme yapar; BERT, GPT gibi transformer mimarilerinin standardıdır.
ELU — Negatif tarafta üstel bir eğri ile aktivasyonu yumuşatır.

Kullanım
python functions.py

Kod, önceden tanımlanmış bir sayı listesi (negatif, pozitif, sıfır ve uç değerler) için tüm fonksiyonların çıktılarını yazdırır. Bu, her fonksiyonun farklı girdi aralıklarındaki davranışını yan yana karşılaştırmayı kolaylaştırır.

Bağımlılıklar
Yalnızca Python'un standart math modülü kullanılır; ek bir kütüphane kurulumu gerektirmez.
