import json

import boto3

RISKLI_PORTLAR = [22, 3389, 3306]


def security_group_listele(bolge):
    ec2 = boto3.client("ec2", region_name=bolge)
    return ec2.describe_security_groups()["SecurityGroups"]


def acik_riskli_kurallar(grup):
    riskler = []
    for kural in grup.get("IpPermissions", []):
        port = kural.get("FromPort")
        for aralik in kural.get("IpRanges", []):
            if aralik.get("CidrIp") == "0.0.0.0/0" and port in RISKLI_PORTLAR:
                riskler.append(port)
    return riskler


def main():
    bolge = "eu-central-1"
    bulgular = []

    for grup in security_group_listele(bolge):
        riskli_portlar = acik_riskli_kurallar(grup)
        if riskli_portlar:
            bulgular.append({
                "grup_id": grup["GroupId"],
                "grup_adi": grup["GroupName"],
                "riskli_portlar": riskli_portlar,
            })

    for bulgu in bulgular:
        print(f"RİSKLİ: {bulgu['grup_id']} ({bulgu['grup_adi']}) - portlar: {bulgu['riskli_portlar']}")

    print(f"{len(bulgular)} riskli güvenlik grubu bulundu.")

    with open("riskli_gruplar.json", "w", encoding="utf-8") as f:
        json.dump(bulgular, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()