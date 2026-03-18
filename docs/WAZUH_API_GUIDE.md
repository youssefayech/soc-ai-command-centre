# Wazuh API Guide

## 📌 Informations générales

Wazuh est une plateforme SIEM composée de :
- Wazuh Manager (API : port 55000)
- Wazuh Indexer (OpenSearch : port 9200)
- Wazuh Dashboard (interface web : port 443)

---

## 🌐 URLs principales

| Service | URL |
|--------|-----|
| Dashboard | https://localhost |
| Manager API | https://localhost:55000 |
| Indexer API | https://localhost:9200 |

---

## 🔐 Credentials API

- **Username**: wazuh-wui  
- **Password**: MyS3cr37P450r.*-

---

## 🔑 Obtenir un token JWT

```bash
curl -s -k -u wazuh-wui:MyS3cr37P450r.*- "https://localhost:55000/security/user/authenticate?raw=true"