# Türkçe hukuk skill’leri

Bu paket, Türkiye’de iş yapan serbest çalışanlar, girişimciler ve küçük firmalar için sekiz Türkçe skill içerir. Şirket türlerini karşılaştırmak, müşteri sözleşmesini incelemek veya siten için bir KVKK aydınlatma metni taslağı hazırlamak gibi işlerde kullanabilirsin.

Mevzuatla ilgili sorularda skill, asistana yürürlükteki kuralları resmî kaynaklardan kontrol etmesini ve yanıtında kaynak bağlantılarını vermesini söyler. İhtiyacına göre bir kontrol listesi veya örnek metin de isteyebilirsin.

## Hukuki uyarı

Hukuki danışmanlığı yalnızca baroya kayıtlı resmi bir avukattan alabilirsiniz. Bu repodaki bilgiler ve skill’lerin ürettiği yanıtlar genel bilgilendirme amaçlıdır. Hukuki danışmanlığın asla yerine geçemez.

Avukatlık ücretini karşılayamıyorsanız bulunduğunuz ilin barosunun adli yardım bürosuna başvurabilirsiniz. Belediyenizin hukuk danışma hattı varsa başvuru koşullarını inceleyebilirsiniz.

Proje geliştiricileri bu bilgilerin veya yanıtların kullanımından doğan zararlardan asla sorumluluk kabul etmez (bkz. [MIT](LICENSE))

## Hangi skill ne işe yarar?

| Skill | Ne için kullanılır? |
| --- | --- |
| [`sirket-kurulusu`](skills/sirket-kurulusu/SKILL.md) | İşletme türlerini karşılaştırma, şirket kurma ve tescil |
| [`serbest-meslek-vergisi`](skills/serbest-meslek-vergisi/SKILL.md) | Fatura, e-SMM, gelir vergisi, stopaj ve KDV |
| [`sozlesmeler`](skills/sozlesmeler/SKILL.md) | Müşteri sözleşmesi hazırlama, teslim, ödeme ve fesih hükümlerini inceleme |
| [`e-ticaret`](skills/e-ticaret/SKILL.md) | İnternetten satış, ön bilgilendirme, cayma ve iade |
| [`kvkk`](skills/kvkk/SKILL.md) | Kişisel veriler, aydınlatma metni, çerezler ve yurt dışına aktarım |
| [`is-hukuku`](skills/is-hukuku/SKILL.md) | İş sözleşmesi, uzaktan çalışma, SGK, izin ve işten ayrılış |
| [`fikri-mulkiyet`](skills/fikri-mulkiyet/SKILL.md) | Marka tescili, yazılım telifi, lisans, patent ve tasarım |
| [`hukuk-turkcesi`](skills/hukuk-turkcesi/SKILL.md) | Dilekçe, resmî yazı ve sözleşme metinlerini yazma veya düzenleme |

## Kurulum

Claude veya ChatGPT’ye yükleyeceğin ZIP dosyalarını [Sürümler](../../releases) sayfasından indir. Tek bir skill için `kvkk.zip` gibi, skill ile aynı adı taşıyan dosyayı seç.

### Claude

- Tüm skill’ler için **Customize → Plugins → Add → Upload plugin** menüsünden `turkish-legal-skills-claude-plugin.zip` dosyasını yükle. [Claude eklenti kılavuzu](https://claude.com/docs/plugins/overview#find-and-add-a-plugin)
- Tek bir skill için **Customize → Skills → Create skill → Upload a skill** menüsünden ilgili ZIP dosyasını yükle. [Claude skill kılavuzu](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### ChatGPT

**Plugins → Skills → Add → Upload from your computer** menüsünden her skill’in ZIP dosyasını ayrı ayrı yükle. **Skills** sekmesine erişim planına ve çalışma alanı ayarlarına bağlıdır. [ChatGPT skill kılavuzu](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Codex

```sh
codex plugin marketplace add btnrv/turkish-legal-skills
codex plugin add turkish-legal-skills@btnrv-turkish-legal-skills
```

### Claude Code

```sh
claude plugin marketplace add btnrv/turkish-legal-skills
claude plugin install turkish-legal-skills@btnrv-turkish-legal-skills
```

## Lisans

[MIT](LICENSE)
