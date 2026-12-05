\# Security Group Auditor



A Python tool that scans the EC2 security groups in your AWS account and reports rules that expose management or database ports (SSH, RDP, MySQL) to the whole internet (`0.0.0.0/0`). It uses \*\*boto3\*\*, the AWS SDK for Python.



\## Risk Criteria



A security group is reported when an inbound rule on one of these ports allows traffic from `0.0.0.0/0`:



| Port | Service | Why it is risky |

|------|---------|-----------------|

| 22 | SSH | Remote command-line access; common brute-force target |

| 3389 | RDP | Remote desktop access on Windows; common attack target |

| 3306 | MySQL | Direct database access |



Web ports such as 80 and 443 are normally public, so they are not reported. Access limited to a single IP address is also not reported.



\## Requirements



\- Python 3.10 or newer

\- AWS CLI

\- An IAM user with EC2 read permissions (`AmazonEC2ReadOnlyAccess`)



\## Installation



```

py -m pip install boto3 pytest

aws configure

```



\## Usage



```

py src\\sg\_denetci.py

```



Example output:



```

RİSKLİ: sg-07a4b9352614d29cf (launch-wizard-4) - portlar: \[22]

5 riskli güvenlik grubu bulundu.

```



The results are also saved to `riskli\_gruplar.json`.



\## Running Tests



```

py -m pytest

```



The tests use sample rules and do not connect to AWS.



\## Security



\- Credentials are never stored in the code or in Git.

\- The tool only reads security group rules. It does not change or delete anything.

\- `.gitignore` excludes JSON output files and credential files.



\---



\# Security Group Auditor (Türkçe)



Bu Python aracı, AWS hesabınızdaki EC2 güvenlik gruplarını tarar ve yönetim ya da veritabanı portlarını (SSH, RDP, MySQL) tüm internete (`0.0.0.0/0`) açan kuralları raporlar. \*\*boto3\*\* kütüphanesini kullanır.



\## Risk Kriterleri



Bir güvenlik grubu, bu portlardan birinde `0.0.0.0/0` kaynağına izin veren bir gelen (inbound) kuralı içeriyorsa raporlanır:



| Port | Servis | Neden riskli |

|------|--------|--------------|

| 22 | SSH | Uzaktan komut satırı erişimi; kaba kuvvet saldırılarının hedefi |

| 3389 | RDP | Windows'ta uzaktan masaüstü erişimi; sık saldırıya uğrar |

| 3306 | MySQL | Veritabanına doğrudan erişim |



80 ve 443 gibi web portları normalde herkese açıktır, bu yüzden raporlanmaz. Tek bir IP adresine izin verilmesi de raporlanmaz.



\## Gereksinimler



\- Python 3.10 veya üstü

\- AWS CLI

\- EC2 okuma yetkisi olan bir IAM kullanıcısı (`AmazonEC2ReadOnlyAccess`)



\## Kurulum



```

py -m pip install boto3 pytest

aws configure

```



\## Kullanım



```

py src\\sg\_denetci.py

```



Örnek çıktı:



```

RİSKLİ: sg-07a4b9352614d29cf (launch-wizard-4) - portlar: \[22]

5 riskli güvenlik grubu bulundu.

```



Sonuçlar ayrıca `riskli\_gruplar.json` dosyasına kaydedilir.



\## Testleri Çalıştırma



```

py -m pytest

```



Testler örnek kurallarla çalışır ve AWS'ye bağlanmaz.



\## Güvenlik



\- Kimlik bilgileri koda yazılmaz ve Git'e eklenmez.

\- Araç yalnızca güvenlik grubu kurallarını okur, hiçbirini değiştirmez ya da silmez.

\- `.gitignore`, JSON çıktı dosyalarını ve kimlik dosyalarını dışarıda tutar.

