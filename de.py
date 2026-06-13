import secrets, base64, hashlib, inspect, requests
import aeshelper

def log(i: any) -> None:
    frame = inspect.currentframe().f_back # 1. 이 함수를 호출한 이전 프레임(호출자)의 정보를 가져옵니다.
    try:
        var_name = [name for name, val in frame.f_locals.items() if val is i] # 2. 호출자의 지역 변수 중에서 현재 인자 'i'의 값과 일치하는 변수명을 찾습니다.
        name_str = var_name[0] if var_name else "Unknown" # 일치하는 변수명이 있으면 첫 번째를 사용하고, 없으면 원래 값만 출력합니다. 
    finally: del frame # 메모리 누수 방지를 위해 프레임 참조 제거
    print(f"{name_str}\n\033[33m{i}\033[0m")


osuver = "20230102"
aeskey = f"osu!-scoreburgr---------{osuver}"


iv = "AAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8="
cks_enc = "/ZSIH02ESOBknqvGhL8v++Tuk2EDYF4XY5seKwQKmv0XaqQKhVDx484AxtYcE7TC/tExA+f0IZElThk3NCRgBQ=="
data = "VokMk1erOBbnRZF2/9g6/c/DlxWAsqFBI+ztTvSbUfo3J+9b9c95ff//7jk0+FhggnhKdHMJpKbswAjHA51Q0DIGISuVGaD2PQwbW/fvxe1ZWxct/EW7aiZsSdovCBzpsYqz3qNtF65u5Hm5H/vB0LQR44icGlarnoAyziuOLDY="


origin = aeshelper.decryptRijndael(aeskey, iv, data).split("\x1f")
log(origin)
cks = aeshelper.decryptRijndael(aeskey, iv, cks_enc)
log(cks)
coc = aeshelper.compute_online_checksum(origin, cks)
log(f"origin[2] == coc = {origin[2] == coc}\n{coc}")
aes_new = aeshelper.encryptRijndael(aeskey, iv, "\x1f".join(origin))
log(f"data == aes_new = {data == aes_new}\n{aes_new}")