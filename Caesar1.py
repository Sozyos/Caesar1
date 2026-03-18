
#凯撒加密函数
def caesar_encrypt(plain_text, shift):
    cipher_text = ""
    for char in plain_text:
        #大写字母处理
        if char.isupper():
            cipher_text += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        #小写字母处理
        elif char.islower():
            cipher_text += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            cipher_text += char
    return cipher_text

#凯撒解密函数
def caesar_decrypt(cipher_text, shift):
    plain_text = ""
    for char in cipher_text:
        #大写字母处理
        if char.isupper():
            plain_text += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
        #小写字母处理
        elif char.islower():
            plain_text += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            plain_text += char
    return plain_text

#暴力破解：遍历0-25所有偏移量
def caesar_brute_force(cipher_text):
    results = []
    for shift in range(26):
        plain_text = caesar_decrypt(cipher_text, shift)
        results.append((shift, plain_text))
    return results

#智能破解：根据英文常用词自动识别正确明文
def smart_attack(cipher_text):
    common_words = ["the", "and", "you", "are", "is", "a", "of", "to", "in", "it", "we", "he", "she"]
    results = caesar_brute_force(cipher_text)
    best_score = -1
    best_result = (0, "")
    
    for shift, text in results:
        score = 0
        for word in common_words:
            if word in text.lower():
                score += 1
        if score > best_score:
            best_score = score
            best_result = (shift, text)
    return best_result

#显示菜单
def show_menu():
    print("=" * 50)
    print("凯撒密码系统")
    print("1. 凯撒加密")
    print("2. 凯撒解密")
    print("3. 破解密文")
    print("4. 退出系统")
    print("=" * 50)

#主程序
def main():
    while True:
        show_menu()
        choice = input("请输入功能序号(1-4)：").strip()

        #1加密
        if choice == "1":
            print("\n----- 凯撒加密 -----")
            plain = input("请输入明文：")
            try:
                shift = int(input("请输入偏移量(1-25)："))
                if 1 <= shift <= 25:
                    cipher = caesar_encrypt(plain, shift)
                    print(f"加密结果：{cipher}\n")
                else:
                    print("错误：偏移量必须在1~25之间！\n")
            except ValueError:
                print("错误：请输入有效数字！\n")

        #2解密
        elif choice == "2":
            print("\n----- 凯撒解密 -----")
            cipher = input("请输入密文：")
            try:
                shift = int(input("请输入偏移量(1-25)："))
                if 1 <= shift <= 25:
                    plain = caesar_decrypt(cipher, shift)
                    print(f"解密结果：{plain}\n")
                else:
                    print("错误：偏移量必须在1~25之间！\n")
            except ValueError:
                print("错误：请输入有效数字！\n")

        #3破解
        elif choice == "3":
            print("\n----- 密码破解 -----")
            cipher = input("请输入需要破解的密文：")
            
            #第一步：暴力破解，显示全部26种结果
            results = caesar_brute_force(cipher)
            print("\n===== 全部破解结果 =====")
            for s, text in results:
                print(f"偏移 {s:2d}：{text}")
            
            #第二步：智能识别，自动给出最正确答案
            best_shift, best_text = smart_attack(cipher)
            print("\n=====================================")
            print(f"智能识别最可能正确结果：")
            print(f"偏移量：{best_shift}")
            print(f"明文：{best_text}")
            print("=====================================\n")

        #4退出
        elif choice == "4":
            print("系统已退出")
            break

        else:
            print("无效输入，请重新选择\n")

if __name__ == "__main__":
    main()