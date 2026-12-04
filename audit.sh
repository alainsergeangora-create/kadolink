#!/bin/bash
FILE="index.html"
PASS=0; FAIL=0
GREEN='\033[0;32m'; RED='\033[0;31m'; BLUE='\033[0;34m'; BOLD='\033[1m'; NC='\033[0m'
ok()   { echo -e "  ${GREEN}✅ $1${NC}"; ((PASS++)); }
fail() { echo -e "  ${RED}❌ $1${NC}"; ((FAIL++)); }
section() { echo -e "\n${BLUE}${BOLD}═══ $1 ═══${NC}"; }
p() { if grep -q "$2" "$FILE" 2>/dev/null; then ok "$1"; else fail "$1 — MANQUANT"; fi; }
cnt() { local c; c=$(grep -c "$2" "$FILE" 2>/dev/null||echo 0); [ "$c" -ge "$3" ] && ok "$1 ($c)" || fail "$1 — $c/$3"; }
echo -e "\n${BOLD}╔═══════════════════════════════════════════╗${NC}"
echo -e "${BOLD}║   KadoLink — Audit code source v2.3      ║${NC}"
echo -e "${BOLD}╚═══════════════════════════════════════════╝${NC}"
echo -e "  $(wc -l < $FILE) lignes\n"
section "1. INFRASTRUCTURE"
p "React 18" "react@18"
p "Babel" "babel.min.js"; p "Tailwind" "cdn.tailwindcss.com"
p "Firebase App" "firebase-app-compat"; p "Firebase Auth" "firebase-auth-compat"
p "Firebase Firestore" "firebase-firestore-compat"; p "QRCode.js" "qrcodejs"
p "jsPDF" "jspdf"; p "jsQR" "jsQR"; p "Config Firebase" "kadolink-b8023"
p "Offline persistence" "enablePersistence"; p "PWA manifest" "rel=\"manifest\""
section "2. BRAND COLORS"
p "Primary #21396D" "#21396D"; p "Secondary #35A8E0" "#35A8E0"; p "Accent #F7D98D" "#F7D98D"
section "3. UTILITAIRES"
p "Storage" "const Storage = {"; p "Storage.get" "Storage\.get("; p "Storage.set" "Storage\.set("
p "Storage.gget" "Storage\.gget("; p "Storage.subscribe" "Storage\.subscribe("
p "CSVExport" "const CSVExport = {"; p "CSVExport.statsByLot" "statsByLot:"
p "CSVExport.statsByAgent" "statsByAgent:"; p "CSVExport.allCards" "allCards:"
p "CSVExport.globalBilling" "globalBilling:"; p "UTF-8 BOM" "BOM\|uFEFF\|text/csv"
p "Crypto PIN" "const Crypto = {"; p "fmtAmount" "const fmtAmount"
section "4. COMPOSANTS UI"
p "Badge" "const Badge = "; p "Spinner" "const Spinner = "; p "Modal" "const Modal = "
p "Btn" "const Btn = "; p "StatCard" "const StatCard = "; p "GiftCardVisual" "const GiftCardVisual = "
section "5. AUTH"
p "LoginPage" "const LoginPage = "; p "Matricule" "matricule"; p "PIN" "pin\|PIN"
p "Email synth" "kadolink\.app"; p "ChangePinPage" "const ChangePinPage = "; p "ForcePin" "mustChangePin"
section "6. NAVIGATION"
p "Sidebar" "const Sidebar = "; p "Topbar" "const Topbar = "
p "Nav stats" "'stats'.*Statistiques"; p "pageLabels stats" "stats.*Statistiques"
p "Route stats" "page === 'stats'.*StatsPage"
section "7. PAGES"
for pg in SuperAdminDashboard AdminDashboard AgentDashboard TenantsPage LotsPage CardsPage ScannerPage UsersPage SettingsPage HistoryPage ProfilePage StatsPage PublicVerifyPage; do
  p "$pg" "const $pg = "; done
section "8. ALERTES STOCK v2.2"
p "alertThreshold" "alertThreshold"; p "EPUISE" "ÉPUISÉ\|EPUISE"; p "Stock bas" "Stock bas"
p "animate-pulse" "animate-pulse"; p "lotsLow" "lotsLow"
section "9. CSV EXPORT v2.3"
p "Export lot" "statsByLot.*user\.tenantId"; p "Export agent" "statsByAgent.*user\.tenantId"
p "Export cartes" "allCards.*user\.tenantId"; p "Facturation btn" "Facturation CSV"
cnt "Appels CSVExport" "CSVExport\." 8
section "10. STATSPAGE v2.3"
p "pctUse" "pctUse"; p "byLot" "const byLot"; p "byAgent" "const byAgent"
p "byAmount" "const byAmount"; p "isSuperAdmin" "isSuperAdmin"
S=$(grep -n "const StatsPage" "$FILE"|head -1|cut -d: -f1)
M=$(awk "NR>$S" "$FILE"|grep -n "useMemo"|head -1|cut -d: -f1)
I=$(awk "NR>$S" "$FILE"|grep -n "if (isSuperAdmin)"|head -1|cut -d: -f1)
[ -n "$M" ]&&[ -n "$I" ]&&[ "$M" -lt "$I" ] && ok "Hooks React ordre correct" || fail "Hooks React — vérifier"
section "11. QR & SCANNER"
p "new QRCode" "new QRCode"; p "jsQR()" "jsQR("; p "getUserMedia" "getUserMedia"; p "REDEEMED" "REDEEMED"
section "12. PDF"
p "jsPDF" "jspdf\.UMD\|new jspdf\|window\.jspdf"; p "html2canvas" "html2canvas("
section "13. MULTI-TENANT"
cnt "user.tenantId" "user\.tenantId" 15; p "AppContext" "const AppContext"; p "useApp" "const useApp"
section "14. UTILISATEURS"
p "Création user" "handleCreateUser\|createUser"; p "Reset PIN" "resetPin\|reset.*pin"; p "Rôle agent" "'agent'"
section "15. FIREBASE"
p "FB_READY" "FB_READY"; p "db.collection" "db\.collection"; p "onSnapshot" "onSnapshot"; p "localStorage" "localStorage"
section "16. VERIF PUBLIQUE"
p "PublicVerifyPage" "const PublicVerifyPage"; p "verify param" "verify=\|params\.get.*verify"
section "17. PARAMETRES"
p "Modifier PIN" "pinForm\|changePIN\|Modifier PIN"; p "alertThreshold input" "alertThreshold"
p "Settings superadmin" "Superadmin global settings\|Plateforme KadoLink"
p "Version 2.3" "Version 2\.3"
TOTAL=$((PASS+FAIL)); PCT=$((PASS*100/TOTAL))
echo -e "\n${BOLD}╔═══════════════════════════════════════════╗${NC}"
echo -e "║  ✅ $PASS validés   ❌ $FAIL manquants"
echo -e "║  📊 Score : $PCT% ($PASS/$TOTAL)"
echo -e "${BOLD}╚═══════════════════════════════════════════╝${NC}"
[ "$FAIL" -eq 0 ] && echo -e "\n${GREEN}${BOLD}🎉 100% — Toutes fonctionnalités présentes !${NC}\n" || echo -e "\n${RED}${BOLD}⚠️  $FAIL échec(s)${NC}\n"
