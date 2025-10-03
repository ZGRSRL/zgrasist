# Proje Asistanı - OneNote Görev Takip Sistemi

Bu proje, OneNote notlarından otomatik olarak görevler çıkarır, hatırlatmalar oluşturur ve takip eder.

## Özellikler

- 📝 OneNote'dan otomatik içerik çekme
- 🤖 LLM destekli görev çıkarma
- 📅 Otomatik hatırlatmalar
- 📊 Görev takip dashboard'u
- 🔄 OneNote'a geri yazma
- 📧 E-posta ve Teams bildirimleri

## Hızlı Başlangıç

### 1) Paketleri Yükle
```bash
pip install -r requirements.txt
```

### 2) Ortam Değişkenlerini Ayarla
```bash
cp env.example .env
# .env dosyasını düzenleyin
```

### 3) Veritabanını Kur
```bash
alembic upgrade head
```

### 4) Uygulamayı Çalıştır
```bash
uvicorn app.main:app --reload
```

### 5) Sağlık Kontrolü
```bash
curl http://localhost:8000/healthz
curl http://localhost:8000/integrations/graph/status
```

### 6) Manuel Senkronizasyon
```bash
curl -X POST http://localhost:8000/jobs/pull-onenote-now
```

### 7) Test Endpoint'leri
```bash
# Örnek görev oluştur
curl -X POST http://localhost:8000/test/create-sample-task

# Test bildirimi gönder
curl -X POST http://localhost:8000/test/send-test-notification

# OneNote geri yazma testi (page_id gerekli)
curl -X POST http://localhost:8000/test/test-backwrite/your-page-id
```

## Azure AD Kurulumu

Detaylı kurulum için `AZURE_SETUP.md` dosyasını inceleyin.

1. Azure Portal'da "App registrations" > "New registration"
2. Uygulama adı: "Proje Asistanı"
3. API Permissions ekleyin:
   - Microsoft Graph > Delegated > Notes.Read
   - Microsoft Graph > Delegated > User.Read
4. Authentication > Public client flows > Allow
5. Client ID ve Tenant ID'yi .env dosyasına ekleyin

## Docker ile Çalıştırma

```bash
docker-compose up -d
```

## Geliştirme

```bash
# Geliştirme modunda çalıştır
make dev

# Veritabanı migration oluştur
make revision

# Migration uygula
make migrate

# Kod formatla
make fmt
```

## API Endpoints

### Temel
- `GET /healthz` - Sağlık kontrolü
- `GET /integrations/graph/status` - OneNote bağlantı durumu

### Görev Yönetimi
- `GET /tasks` - Görevleri listele
- `GET /tasks/{task_id}` - Tek görev getir
- `POST /tasks` - Yeni görev oluştur
- `PATCH /tasks/{task_id}` - Görev güncelle
- `DELETE /tasks/{task_id}` - Görev sil
- `GET /tasks/stats/summary` - Görev istatistikleri

### İşlemler
- `POST /jobs/pull-onenote-now` - Manuel OneNote çekme

### Test
- `POST /test/create-sample-task` - Örnek görev oluştur
- `POST /test/send-test-notification` - Test bildirimi gönder
- `POST /test/test-backwrite/{page_id}` - OneNote geri yazma testi

## Kullanım

1. Dashboard'a erişin: http://localhost:8000
2. OneNote bağlantısını test edin
3. Notları senkronize edin
4. Çıkarılan görevleri görüntüleyin ve yönetin

