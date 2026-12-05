from src.sg_denetci import acik_riskli_kurallar
def test_ssh_herkese_acikse_bulunur():
    grup = {
        "IpPermissions": [
            {
                "FromPort": 22,
                "IpRanges": [{"CidrIp": "0.0.0.0/0"}],
            }
        ]
    }
    assert acik_riskli_kurallar(grup) == [22]
def test_ssh_sadece_belirli_ipye_aciksa_risk_yok():
    grup = {
        "IpPermissions": [
            {
                "FromPort": 22,
                "IpRanges": [{"CidrIp": "203.0.113.10/32"}],
            }
        ]
    }
    assert acik_riskli_kurallar(grup) == []
def test_web_portu_herkese_acik_olsa_da_risk_yok():
    grup = {
        "IpPermissions": [
            {
                "FromPort": 80,
                "IpRanges": [{"CidrIp": "0.0.0.0/0"}],
            }
        ]
    }
    assert acik_riskli_kurallar(grup) == []