#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Instagram Takip Kontrolü
Kullanım: python3 takip.py
"""

def banner():
    print("\n" + "="*50)
    print("   📱 INSTAGRAM TAKİP KONTROL ARACI 📱")
    print("="*50 + "\n")

def parse_usernames(input_text):
    """Virgülle ayrılmış kullanıcı adlarını parse et"""
    usernames = [u.strip() for u in input_text.split(',') if u.strip()]
    return usernames

def get_following():
    """Takip ettiğin kullanıcıları al"""
    print("🔵 ADIM 1: Takip Ettikleriniz")
    print("-" * 50)
    print("Takip ettiğiniz kullanıcı adlarını virgülle ayırarak girin:")
    print("Örnek: ahmet.mehmet,benten,elif.zumra\n")
   
    following_input = input("👉 Takip ettikleriniz: ").strip()
   
    if not following_input:
        print("❌ Hata: En az bir kullanıcı adı girmelisiniz!")
        return None
   
    following = parse_usernames(following_input)
    print(f"\n✅ {len(following)} kişiyi takip ediyorsunuz\n")
   
    return following

def get_followers():
    """Seni takip edenleri al"""
    print("🟢 ADIM 2: Sizi Takip Edenler")
    print("-" * 50)
    print("Sizi takip eden kullanıcı adlarını virgülle ayırarak girin:")
    print("Örnek: zeynep.ay,can.deniz,ayse.yilmaz\n")
   
    followers_input = input("👉 Sizi takip edenler: ").strip()
   
    if not followers_input:
        print("❌ Hata: En az bir kullanıcı adı girmelisiniz!")
        return None
   
    followers = parse_usernames(followers_input)
    print(f"\n✅ {len(followers)} takipçiniz var\n")
   
    return followers

def find_not_following_back(following, followers):
    """Seni takip etmeyenleri bul"""
    follower_set = set(followers)
    not_following_back = [user for user in following if user not in follower_set]
    return not_following_back

def display_results(following, followers, not_following_back):
    """Sonuçları göster"""
    print("\n" + "="*50)
    print("   📊 SONUÇLAR")
    print("="*50 + "\n")
   
    print(f"📈 Takip ettikleriniz: {len(following)}")
    print(f"📈 Takipçileriniz: {len(followers)}")
    print(f"📉 Sizi takip etmeyenler: {len(not_following_back)}\n")
   
    if not_following_back:
        print("❌ SİZİ TAKİP ETMEYENLER:")
        print("-" * 50)
        for i, user in enumerate(not_following_back, 1):
            print(f"{i}. @{user}")
            print(f"   🔗 https://instagram.com/{user}")
        print()
    else:
        print("🎉 Harika! Takip ettiğiniz herkes sizi de takip ediyor!")
   
    print("="*50 + "\n")

def save_to_file(not_following_back):
    """Sonuçları dosyaya kaydet"""
    if not not_following_back:
        return
   
    save = input("📁 Sonuçları dosyaya kaydetmek ister misiniz? (e/h): ").strip().lower()
   
    if save == 'e':
        filename = "takip_etmeyenler.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("SİZİ TAKİP ETMEYENLER\n")
            f.write("="*50 + "\n\n")
            for i, user in enumerate(not_following_back, 1):
                f.write(f"{i}. @{user}\n")
                f.write(f"   https://instagram.com/{user}\n\n")
       
        print(f"✅ Sonuçlar '{filename}' dosyasına kaydedildi!\n")

def main():
    """Ana fonksiyon"""
    banner()
   
    # Takip ettiklerini al
    following = get_following()
    if following is None:
        return
   
    # Takipçileri al
    followers = get_followers()
    if followers is None:
        return
   
    # Seni takip etmeyenleri bul
    not_following_back = find_not_following_back(following, followers)
   
    # Sonuçları göster
    display_results(following, followers, not_following_back)
   
    # Dosyaya kaydetme seçeneği
    save_to_file(not_following_back)
   
    # Tekrar çalıştırma seçeneği
    again = input("🔄 Yeni bir analiz yapmak ister misiniz? (e/h): ").strip().lower()
    if again == 'e':
        print("\n")
        main()
    else:
        print("\n👋 Görüşmek üzere!\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Program kullanıcı tarafından sonlandırıldı.\n")
    except Exception as e:
        print(f"\n❌ Hata oluştu: {e}\n")
