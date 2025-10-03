# Azure AD Kurulum Rehberi

Bu rehber, Proje Asistanı'nın OneNote'a erişebilmesi için Azure AD uygulama kaydı oluşturma adımlarını içerir.

## 1. Azure Portal'a Erişim

1. [Azure Portal](https://portal.azure.com) adresine gidin
2. Kurumsal hesabınızla giriş yapın (26051677@arcelik.com)

## 2. App Registration Oluşturma

1. Sol menüden **Azure Active Directory** > **App registrations** seçin
2. **New registration** butonuna tıklayın
3. Aşağıdaki bilgileri girin:
   - **Name**: `Proje Asistanı`
   - **Supported account types**: `Accounts in this organizational directory only`
   - **Redirect URI**: `http://localhost:8000/auth/callback` (Web)
4. **Register** butonuna tıklayın

## 3. API Permissions Ayarlama

1. Oluşturulan uygulamaya tıklayın
2. Sol menüden **API permissions** seçin
3. **Add a permission** butonuna tıklayın
4. **Microsoft Graph** seçin
5. **Delegated permissions** seçin
6. Aşağıdaki izinleri ekleyin:
   - `Notes.Read` - OneNote notlarını okuma
   - `Notes.ReadWrite` - OneNote notlarını okuma/yazma (opsiyonel)
   - `User.Read` - Kullanıcı profil bilgilerini okuma
7. **Add permissions** butonuna tıklayın
8. **Grant admin consent** butonuna tıklayın (IT yöneticisi gerekebilir)

## 4. Client Secret Oluşturma

1. Sol menüden **Certificates & secrets** seçin
2. **New client secret** butonuna tıklayın
3. **Description**: `Proje Asistanı Secret`
4. **Expires**: `24 months` seçin
5. **Add** butonuna tıklayın
6. **Value** kısmını kopyalayın (bir daha gösterilmeyecek!)

## 5. Authentication Ayarları

1. Sol menüden **Authentication** seçin
2. **Allow public client flows** seçeneğini **Yes** yapın
3. **Save** butonuna tıklayın

## 6. Bilgileri .env Dosyasına Ekleme

1. Proje klasöründeki `.env` dosyasını açın
2. Aşağıdaki bilgileri doldurun:

```env
# Azure AD App Registration
AZURE_TENANT_ID=your-tenant-id-here
AZURE_CLIENT_ID=your-client-id-here
AZURE_CLIENT_SECRET=your-client-secret-here

# Database
DATABASE_URL=sqlite:///./project_assistant.db

# OpenAI API (opsiyonel - LLM için)
OPENAI_API_KEY=your-openai-api-key

# Notification Settings
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Teams Webhook (opsiyonel)
TEAMS_WEBHOOK_URL=your-teams-webhook-url

# Application Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### Azure Bilgilerini Bulma:

- **AZURE_TENANT_ID**: Azure AD > Overview > Tenant ID
- **AZURE_CLIENT_ID**: App Registration > Overview > Application (client) ID
- **AZURE_CLIENT_SECRET**: Yukarıda oluşturduğunuz secret value

## 7. Test Etme

1. Uygulamayı başlatın: `python main.py`
2. Dashboard'a gidin: http://localhost:8000
3. OneNote sekmesine gidin
4. "Bağlantıyı Test Et" butonuna tıklayın

## Sorun Giderme

### "Insufficient privileges" Hatası
- IT yöneticisinden admin consent alın
- API permissions'da "Grant admin consent" butonuna tıklayın

### "Application not found" Hatası
- Client ID'nin doğru olduğundan emin olun
- Tenant ID'nin doğru olduğundan emin olun

### "Invalid client secret" Hatası
- Client secret'ın doğru kopyalandığından emin olun
- Secret'ın süresi dolmamış olmalı

## Güvenlik Notları

- Client secret'ı güvenli tutun
- .env dosyasını git'e commit etmeyin
- Production'da daha güçlü secret'lar kullanın
- Düzenli olarak secret'ları yenileyin

## Destek

Sorun yaşarsanız:
1. README.md dosyasını kontrol edin
2. Azure AD loglarını kontrol edin
3. IT departmanından yardım alın

