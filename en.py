import secrets, base64, hashlib, inspect, requests
import aeshelper

def log(i: any) -> None:
    frame = inspect.currentframe().f_back # 1. 이 함수를 호출한 이전 프레임(호출자)의 정보를 가져옵니다.
    try:
        var_name = [name for name, val in frame.f_locals.items() if val is i] # 2. 호출자의 지역 변수 중에서 현재 인자 'i'의 값과 일치하는 변수명을 찾습니다.
        name_str = var_name[0] if var_name else "Unknown" # 일치하는 변수명이 있으면 첫 번째를 사용하고, 없으면 원래 값만 출력합니다. 
    finally: del frame # 메모리 누수 방지를 위해 프레임 참조 제거
    print(f"{name_str}\n\033[31m{i}\033[0m")

bearer = "ILoveDebian"
origin = ["01048897738", "프리티_pretty_プリティー_773889", "", bearer]
osuver = "20230102"
aeskey = f"osu!-scoreburgr---------{osuver}"
iv = base64.b64encode(secrets.token_bytes(32)).decode('utf-8')
iv = "AAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8=" #디버깅요으로 iv 값 고정함
log(aeskey)
log(iv)

cks = aeshelper.compute_online_checksum(origin, "")
log(cks)
origin[2] = aeshelper.compute_online_checksum(origin, cks)

cks_enc = aeshelper.encryptRijndael(aeskey, iv, cks)
log(cks_enc)

data = aeshelper.encryptRijndael(aeskey, iv, "\x1f".join(origin))
log(data)


##########

""" url = "http://10.0.0.10:1434/send"
headers = {"Authorization": f"Bearer {bearer}"}
data = {
    "iv": "AAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8=",
    "cks": "/ZSIH02ESOBknqvGhL8v++Tuk2EDYF4XY5seKwQKmv0Xa...",
    "data": "VokMk1erOBbnRZF/9g6/c/DlxWASqFBI+ztTvSbUfo3J+9b..."
}
result = requests.post(url, headers=headers, data=data) """