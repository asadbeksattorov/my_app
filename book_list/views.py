from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def book_list(request):
    html="""
    <h1>Kitoblar olamiga xush kelibsiz</h1>
    <a href="O'tkan kunlar/">O‘tkan kunlar >>> </a><br><br>
    <a href="Mehrobdan chayon/">Mehrobdan chayon >>> </a><br><br>
    <a href="Ikki eshik orasi/">Ikki eshik orasi >>> </a><br><br>
    <a href="Dunyoning ishlari/">Dunyoning ishlari >>> </a><br><br>
    <a href="Jinoyat va jazo/">Jinoyat va jazo >>> </a><br><br>
    <a href="1984/">1984 >>> </a><br><br>
    <a href="Martin Iden/">Martin Iden >>> </a><br><br>
    <a href="Alkimyogar/">Alkimyogar >>> </a><br><br>
    <a href="Rich Dad Poor Dad/">Rich Dad Poor Dad >>> </a><br><br>
    <a href="Atomic Habits/">Atomic Habits >>> </a><br><br>
    """
    return HttpResponse(html)

def about_book(request, book):
    if book=="O'tkan kunlar":
        html=f"""<h3>{book}</h3>Bu roman o‘zbek adabiyotining eng muhim asarlaridan biri hisoblanadi. Asarda Otabek va Kumushning muhabbati orqali eski an’analar va yangi qarashlar to‘qnashuvi tasvirlangan. Jamiyatdagi adolatsizlik, urf-odatlar va insoniy tuyg‘ular chuqur yoritilgan.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book=="Mehrobdan chayon":
        html=f""" <h3> {book} </h3> Asar diniy muhitdagi ikkiyuzlamachilik va jaholatni tanqid qiladi. Qahramonlar orqali jamiyatdagi muammolar ochib beriladi. Roman o‘quvchini haqiqatni anglashga undaydi va insoniylik, adolat haqida o‘ylashga majbur qiladi.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Ikki eshik orasi":
        html = f"""<h3>{book}</h3>Bu roman inson taqdiri, urushning og‘ir oqibatlari va hayot sinovlari haqida. Turli qahramonlar hayoti orqali sabr, mehr va insoniylik qadri ko‘rsatiladi. Juda ta’sirli va hayotiy voqealarga boy asar.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Dunyoning ishlari":
        html = f"""<h3>{book}</h3>Asar oddiy odamlarning kundalik hayoti haqida hikoya qiladi. Unda insoniy munosabatlar, mehr, ota-ona qadri va hayotdagi kichik quvonchlar tasvirlangan. Juda sodda, ammo chuqur ma’noli hikoyalar to‘plami hisoblanadi<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Jinoyat va jazo":
        html = f"""<h3>{book}</h3>Asar Raskolnikov ismli yigitning jinoyati va ichki azoblari haqida. U o‘zini oqlashga harakat qiladi, lekin vijdon uni qiynaydi. Roman inson ruhiyati, gunoh va tavba masalalarini chuqur tahlil qiladi.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "1984":
        html = f"""<h3>{book}</h3>Bu distopik roman totalitar jamiyatni tasvirlaydi. Har bir inson nazorat ostida yashaydi. Asar erkinlik, haqiqat va inson huquqlari haqida o‘ylashga undaydi. Juda dolzarb va ogohlantiruvchi mazmunga ega.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Martin Iden":
        html = f"""<h3>{book}</h3>Asar kambag‘al yigitning o‘z ustida ishlashi va yozuvchi bo‘lish yo‘lidagi kurashi haqida. U muvaffaqiyatga erishadi, ammo baxt topa olmaydi. Roman mehnat, orzu va hayot ma’nosi haqida chuqur fikr beradi.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Alkimyogar":
        html = f"""<h3>{book}</h3>Bu asar o‘z orzularini amalga oshirish haqida. Bosh qahramon o‘z “taqdir yo‘li”ni izlab sayohat qiladi. Roman insonni o‘ziga ishonishga, orzularidan voz kechmaslikka undaydi.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Rich Dad Poor Dad":
        html = f"""<h3>{book}</h3>Kitob moliyaviy savodxonlik haqida. Unda boy va kambag‘al insonlarning fikrlash tarzi solishtiriladi. O‘quvchiga pulni boshqarish, investitsiya qilish va mustaqil fikrlashni o‘rgatadi.<br><a href='../'> <<< ortga </a><br><br>"""
    elif book == "Atomic Habits":
        html = f"""<h3>{book}</h3>Bu kitob kichik odatlarning katta natijalarga olib kelishini tushuntiradi. Har kuni ozgina o‘zgarish qilish orqali hayotni yaxshilash mumkinligi ko‘rsatiladi. Juda foydali va amaliy maslahatlar bilan boy.<br><a href='../'> <<< ortga </a><br><br>"""
    else:
        html=("""<a href='../'> <<< ortga </a><br><br> mavjud bo'lmagan sahifa""")
    return HttpResponse(html)
