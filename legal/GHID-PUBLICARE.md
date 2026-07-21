# Cum publici pagina „Livrare” pe PescuitSH

## De ce ai nevoie de ea

Netopia Payments cere pe site, printre altele:

1. Termeni și condiții (inclusiv modalități de plată)
2. **Politică de livrare** a produselor/serviciilor
3. **Politică de retur / anulare**
4. Confidențialitate / GDPR

Fișierele din acest folder acoperă punctele 2–3 într-un singur document, adaptat modelului tău (marketplace tip OLX + plăți Netopia doar pentru promovări).

## Conținut gata de folosit

| Fișier | Rol |
|--------|-----|
| `livrare.html` | De lipit în Admin → Pagini de conținut (HTML) |
| `livrare.md` | Variantă lizibilă / backup |
| `termeni-adaugare-livrare.html` | Paragraf de adăugat în Termeni (secțiune responsabilitate / livrare) |

## Publicare în Admin (recomandat)

În panoul actual există chei fixe: `terms`, `privacy`, `cookies`, `gdpr`, `advertising`, `contact_info` — **nu există încă `delivery`**.

### Varianta A — rapidă (suficientă pentru Netopia)

1. Deschide **Admin → Pagini de conținut → Termeni și condiții**
2. La finalul conținutului (sau după secțiunea Responsabilitate), lipește și conținutul din `livrare.html` **sau** adaugă măcar blocul din `termeni-adaugare-livrare.html` + un link intern „vezi detalii”
3. Ideal: creează totuși o pagină publică separată `/livrare` (Varianta B) — Netopia vrea politică de livrare vizibilă

### Varianta B — profesionistă (recomandată)

În codul aplicației (ruta + ContentPage):

1. Adaugă în lista de pagini admin: `{ key: "delivery", title: "Livrare", icon: "📦" }`
2. Adaugă rută publică: `livrare` → același component ca Termeni, cu `pageKey: "delivery"`
3. Default title: `Livrare, anulare și retur`
4. Default content: conținutul din `livrare.html`
5. Link în footer, lângă Termeni / Confidențialitate / Cookies
6. În Admin, creează/editează pagina `delivery` și lipește HTML-ul

### Meta description sugerată

```text
Cum funcționează livrarea pe PescuitSH: marketplace între utilizatori (fără livrare de produse de către platformă) și livrarea digitală a pachetelor de promovare plătite prin Netopia Payments.
```

## Checklist Netopia (footer + pagini)

- [ ] Termeni și condiții (actualizați, cu mențiune Netopia + livrare)
- [ ] Pagina Livrare / Anulare / Retur publică și linkuită
- [ ] Confidențialitate + cookies / GDPR
- [ ] Date firmă în footer: ELEM COMPANY SRL, CUI 20443584 (+ Reg. Com. și adresă când le completezi)
- [ ] Badge Netopia + ANPC / SAL (deja pregătite în footer)
- [ ] Prețuri pachete promovare vizibile înainte de plată
- [ ] Bifă acceptare termeni la checkout promovare (recomandat Netopia)

## Mesaj scurt pentru utilizatori (poți pune și pe pagina de promovare)

> PescuitSH nu vinde și nu livrează produsele din anunțuri. Tranzacțiile sunt între utilizatori. Plata cu cardul (Netopia) este doar pentru pachetele digitale de promovare a anunțurilor; după confirmarea plății, promovarea se activează electronic în cont.

## Notă

Textul este redactat pe baza funcționării reale a site-ului (marketplace + Netopia pentru promovări). Nu înlocuiește consultanță juridică; dacă ai avocat, merită o privire rapidă înainte de publicare (mai ales clauzele OUG 34/2014 și datele complete ale firmei).
