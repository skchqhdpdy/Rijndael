from flask import Flask, request, jsonify
import aeshelper
import signal
import sys

app = Flask(__name__)

app.json.ensure_ascii = False

# 설정
OSUVER = "20230102"
AESKEY = f"osu!-scoreburgr---------{OSUVER}"

# 서버 종료 핸들러 (Ctrl + C)
def signal_handler(sig, frame):
    print("\n서버를 종료합니다...")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

@app.route('/send', methods=['POST'])
def handle_request():
    # 1. 헤더 출력
    print("\n" + "="*50)
    print("--- [NEW REQUEST] ---")
    print("HEADERS:")
    for key, value in request.headers.items():
        print(f"  {key}: {value}")

    # 2. 바디(Form Data) 출력
    print("\nBODY (Raw Form Data):")
    for key, value in request.form.items():
        print(f"  {key}: {value}")

    try:
        # 데이터 수신
        iv = request.form.get('iv')
        cks_enc = request.form.get('cks')
        data_enc = request.form.get('data')
        
        # 3. 복호화 및 복호화 결과 출력
        origin = aeshelper.decryptRijndael(AESKEY, iv, data_enc).split("\x1f")
        
        s = aeshelper.decryptRijndael(AESKEY, iv, cks_enc)
        
        print("\nDECRYPTED DATA:")
        print(f"  Origin List: {origin}")
        print(f"  Checksum(s): {s}")

        # 체크섬 검증
        coc = aeshelper.compute_online_checksum(origin, s)
        
        if origin[2] != coc:
            print(f"  [!] Checksum Mismatch: {origin[2]} != {coc}")
            return jsonify({"status": 401, "message": "변조된 값"}), 401
        
        print(f"  [+] Checksum Verified!")
        print("="*50 + "\n")
        
        return jsonify({"status": 200, "message": "성공", "data": origin}), 200

    except Exception as e:
        print(f"\n[!] Error: {str(e)}")
        print("="*50 + "\n")
        return jsonify({"status": 500, "message": str(e)}), 500

if __name__ == '__main__':
    print("서버가 시작되었습니다. (종료: Ctrl + C)")
    app.run(host='0.0.0.0', port=1434)