import hashlib
from py3rijndael import Pkcs7Padding
from py3rijndael import RijndaelCbc
from base64 import b64decode, b64encode

def decryptRijndael(aeskey: str, iv: str, data: str) -> str:
    """
	Where the magic happens

	aeskey -- AES key (string) \n
	iv -- iv thing (string) \n
	data -- data to decrypt (string) \n
	"""
    aes = RijndaelCbc(
        key=aeskey.encode(),
        iv=b64decode(iv),
        padding=Pkcs7Padding(32),
        block_size=32,
    )
    return aes.decrypt(b64decode(data)).decode("utf-8")

def encryptRijndael(aeskey: str, iv: str, data: str) -> str:
    """
	AES CBC 모드로 데이터를 암호화하는 함수

	aeskey -- AES 키 (string) \n
	iv -- 초기화 벡터 (string) \n
	data -- 암호화할 평문 데이터 (string) \n
	"""
    aes = RijndaelCbc(
        key=aeskey.encode(),
        iv=b64decode(iv),
        padding=Pkcs7Padding(32),
        block_size=32,
    )
    return b64encode(aes.encrypt(data.encode())).decode("latin_1")

def compute_online_checksum(origin: list, osu_client_hash: str) -> str:
    return hashlib.md5(f"chickenmcnuggets{origin[0]}o15{origin[3]}smustard{origin[1]}uu{osu_client_hash}Q".encode()).hexdigest()