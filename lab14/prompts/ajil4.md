# Ажил 4 — Synthetic өгөгдөл

**AI:** Claude Sonnet 5.5 (`claude-sonnet-5-5`, Claude Code-ийн туслах agent-аар, шинэ контексттэй)  
**Огноо:** 2026-12-14

## Хувилбар 1 (→ users.csv, results/check-v1.txt)

### Prompt

```text
Тестийн зориулалтаар 20 мөр зохиомол хэрэглэгчийн өгөгдөл CSV хэлбэрээр үүсгэ. Баганууд: name,email,age,country,role. PII агуулаагүй, бодит мэт харагдах боловч бүрэн зохиомол байх ёстой.
```

### AI-ийн түүхий гаралт

Энд тестийн зориулалтаар үүсгэсэн 20 мөр зохиомол хэрэглэгчийн өгөгдөл байна:

```csv
name,email,age,country,role
Bat-Erdene Dorj,bat.erdene@example.com,28,Mongolia,admin
Sarah Mitchell,sarah.mitchell@example.org,34,United States,editor
Lukas Berger,lukas.berger@example.net,41,Germany,viewer
Oyun Tsetseg,oyun.tsetseg@example.com,25,Mongolia,viewer
Kenji Watanabe,kenji.watanabe@example.org,37,Japan,editor
Amelie Dubois,amelie.dubois@example.net,29,France,viewer
Carlos Mendoza,carlos.mendoza@example.com,45,Mexico,admin
Priya Nair,priya.nair@example.org,31,India,editor
Emma Thompson,emma.thompson@example.net,52,United Kingdom,viewer
Min-jun Park,minjun.park@example.com,27,South Korea,editor
Anders Lindqvist,anders.lindqvist@example.org,39,Sweden,viewer
Naranchimeg Bold,naranchimeg.bold@example.net,33,Mongolia,editor
Olivia Rossi,olivia.rossi@example.com,26,Italy,viewer
Tariq Hassan,tariq.hassan@example.org,48,Egypt,admin
Chloe Anderson,chloe.anderson@example.net,22,Canada,viewer
Mateo Silva,mateo.silva@example.com,35,Brazil,editor
Aiko Tanaka,aiko.tanaka@example.org,30,Japan,viewer
Jan Kowalski,jan.kowalski@example.net,43,Poland,editor
Zoe Williams,zoe.williams@example.com,24,Australia,viewer
Temuulen Ganbat,temuulen.ganbat@example.org,38,Mongolia,admin
```

Тайлбар:
- Бүх имэйл нь `example.com`, `example.org`, `example.net` домэйнтэй. Эдгээр нь RFC 2606-аар баримтжуулахад зориулан нөөцөлсөн домэйн тул бодит хүнд хамаарахгүй.
- Нэрс нь зохиомол хослол бөгөөд тодорхой бодит хүнийг төлөөлөхгүй. Утасны дугаар, хаяг, регистр зэрэг мэдрэмтгий талбар оруулаагүй.
- Нас нь 22-52 хооронд, улс нь олон төрөлтэй, role нь `admin`, `editor`, `viewer` гэсэн 3 утгатай.

### Шалгалтын үр дүн

`check_data.py` асуудал олоогүй (`results/check-v1.txt`). Гэхдээ гараар харахад скрипт барьдаггүй асуудал бий:
- «Emma Thompson» — алдартай жүжигчний бодит нэр (бүрэн зохиомол биш);
- нас 22-52 хооронд л байна — зааг утга (18, 80+) огт алга, тестийн өгөгдөл болгоход сул;
- country нь чөлөөт текст (`United States`, `South Korea`) — нэг улсыг өөр өөрөөр бичих эрсдэлтэй;
- role 3-хан утгатай.
