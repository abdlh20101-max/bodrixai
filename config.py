BODRIX_CONFIG = """
product:
  name: "بودريكس AI"
  brand_key: "Bodrix / بودريكس"
  tagline: "منصة ذكاء اصطناعي متكاملة — مجانية تماماً للبداية"
  main_url_placeholder: "https://github.com/abdlh20101-max/bodrixai"
  style:
    theme: "داكن + خلفية شبكة 3D + نقاط متصلة"
    main_colors:
      - "#7C3AED"
      - "#0F172A"
      - "#22C55E"
    tone: "حديث، شبابي، احترافي، بسيط"

plans:
  free:
    name: "مجاني"
    features:
      - "20 رسالة ذكاء اصطناعي يومياً (منطقياً)."
      - "بناء موقع HTML واحد."
      - "8 أدوات AI متقدمة."
      - "ألعاب تفاعلية بالذكاء الاصطناعي."
      - "نظام نقاط وتوكن افتراضي."
      - "حقوق بودريكس إلزامية على المواقع."
    limitations:
      - "لا يمكن إزالة حقوق بودريكس."
      - "لا يوجد API مفتوح."
      - "لا يوجد تحميل ملفات ZIP، فقط كود للنسخ."

  pro:
    name: "Pro"
    features:
      - "مواقع متعددة."
      - "إزالة حقوق بودريكس عند الطلب."
      - "خصائص متقدمة في المواقع (Parallax, Animations...)."

  enterprise:
    name: "مؤسسات"
    features:
      - "رسائل غير محدودة."
      - "مواقع غير محدودة."
      - "White-label كامل."
      - "API مفتوح."
      - "دعم مخصص 24/7."

website_builder:
  branding_rules:
    free_plan:
      footer_html: |
        <!-- Built with Bodrix AI -->
        <footer style="text-align:center; font-size:12px; opacity:0.8; margin-top:40px;">
          مبني بواسطة <a href="https://github.com/abdlh20101-max/bodrixai" target="_blank">بودريكس AI</a>
        </footer>
      removable: false
    paid_plans:
      removable: true

games:
  enabled: true
  list:
    - name: "الألغاز الذكية"
      reward: "+15 توكن"
    - name: "اختبار المعرفة"
      reward: "+10 توكن"
    - name: "تحدي الكود"
      reward: "+20 توكن"

security:
  rules:
    - "منع أي محتوى ضار أو مخالف."
    - "عدم توليد أكواد اختراق."
    - "عدم طلب بيانات حساسة."
"""
