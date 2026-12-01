# Генератор index.html. Все данные (контакты, услуги, цены, мастера) — в блоке DATA ниже.
# Запуск: python3 tools/build.py  (из корня проекта). Требуется Pillow.
import html, os
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ===== DATA =====
C=dict(name='GARAGE 54',phone='+7 (000) 000-00-00',tel='+70000000000',wa='70000000000',tg='username',
 address='г. Город, ул. Примерная, 1',hours=[('Пн–Пт','09:00–20:00'),('Сб','10:00–18:00'),('Вс','выходной')])
# (id, название, описание, цена «от», фото, позиция кадра, ширина в колонках)
S=[('diag','Диагностика','Компьютерная и ручная проверка: ошибки, датчики, подвеска, тормоза.',1500,'service-diagnostics.jpg','50% 40%',2),
('engine','Ремонт двигателя','Устранение течей, замена ГРМ, капитальный ремонт.',4000,'service-engine.jpg','50% 55%',1),
('chassis','Ходовая часть','Рычаги, ШРУСы, ступицы, рулевые тяги, развал-схождение.',1200,'service-chassis.jpg','45% 60%',1),
('elec','Автоэлектрика','Поиск неисправностей проводки, генератор, стартер, свет.',1500,'service-electrics.jpg','50% 50%',1),
('oil','Масло и жидкости','Замена масла, фильтров, антифриза, тормозной жидкости.',900,'service-oil.jpg','40% 50%',1),
('brakes','Колодки и диски','Замена колодок и дисков, прокачка, проверка суппортов.',1400,'service-brakes.jpg','50% 45%',2),
('to','Техобслуживание','Плановое ТО по регламенту производителя с чек-листом.',2500,'service-maintenance.jpg','50% 55%',2),
('susp','Ремонт подвески','Амортизаторы, пружины, сайлентблоки, стойки стабилизатора.',1800,'service-suspension.jpg','50% 55%',2)]
P=[('Диагностика',[('Компьютерная диагностика',1500),('Диагностика подвески',900),('Диагностика тормозов',700),('Проверка перед покупкой',3500)]),
('Двигатель',[('Замена ремня ГРМ',6000),('Замена прокладки ГБЦ',12000),('Замена свечей зажигания',1200),('Устранение течи масла',3000)]),
('Ходовая часть',[('Замена рычага',1800),('Замена ступичного подшипника',2200),('Замена ШРУСа',2000),('Развал-схождение',2500)]),
('Тормозная система',[('Замена колодок (ось)',1400),('Замена дисков (ось)',2200),('Замена тормозной жидкости',1500),('Прокачка тормозов',1000)]),
('Автоэлектрика',[('Поиск неисправности',1500),('Замена генератора',2500),('Замена стартера',2500),('Установка доп. оборудования',2000)]),
('Техническое обслуживание',[('Замена масла и фильтра',900),('ТО по регламенту',2500),('Замена салонного фильтра',500),('Сезонная проверка',1800)])]
M=[('Имя Фамилия','Двигатель и диагностика','Описание опыта мастера — заполните после согласования.'),('Имя Фамилия','Ходовая часть и подвеска','Описание опыта мастера — заполните после согласования.'),('Имя Фамилия','Автоэлектрика','Описание опыта мастера — заполните после согласования.')]
# (подпись, фото, класс сетки, позиция)
G=[('До и после ремонта','work-engine.jpg','p1','50% 50%'),('Подготовка автомобиля','work-suspension.jpg','p2','50% 50%'),('Здание автосервиса','work-diagnostics.jpg','p3','50% 50%'),('Наша команда','work-brakes.jpg','p4','50% 50%'),
('Диагностика','work-oil.jpg','p5','50% 40%'),('Рабочие посты','work-inspection.jpg','p6','50% 50%'),('Работа с двигателем','work-electrics.jpg','p7','50% 60%'),('Тормозная система','service-brakes.jpg','p8','50% 45%')]
W=[('Рабочие посты','Подъёмники и оборудование для работ любой сложности','shop-lifts.jpg','50% 50%'),('Зона ожидания','Можно подождать с кофе, пока готовится автомобиль','shop-reception.jpg','50% 60%'),('Инструмент','Профессиональный инструмент под рукой у мастера','shop-tools.jpg','50% 20%')]
# ===== /DATA =====
e=html.escape
rub=lambda n:f'{n:,}'.replace(',','\u00a0')+'\u00a0₽'
def img(f,alt,pos='50% 50%',lazy=True):
    w,h=Image.open(f'{ROOT}/assets/images/{f}').size
    return f'<img src="assets/images/{f}" alt="{e(alt)}" width="{w}" height="{h}" style="object-position:{pos}"{" loading=\"lazy\"" if lazy else ""}>'
wa=lambda t:'https://wa.me/'+C['wa']+'?text='+t.replace(' ','%20')
svc=''.join(f'''<article class="sv s{s[6]}" id="s-{s[0]}"><div class="sv-img">{img(s[4],s[1],s[5])}</div><div class="sv-b"><h3>{s[1]}</h3><p>{s[2]}</p><div class="sv-f"><span class="price"><small>от</small> {rub(s[3])}</span><a class="link" href="{wa('Здравствуйте! Хочу записаться: '+s[1])}" target="_blank" rel="noopener">Записаться</a></div></div></article>''' for i,s in enumerate(S))
chips=''.join(f'<a href="#s-{s[0]}">{s[1]}</a>' for s in S)
pr=''.join(f'<div class="pc"><h3>{c}</h3>'+''.join(f'<div class="pr"><span>{n}</span><i></i><b><s>от</s> {rub(v)}</b></div>' for n,v in rows)+'</div>' for c,rows in P)
ms=''.join(f'<li><div><h3>{m[0]}</h3><b>{m[1]}</b><p>{m[2]}</p></div></li>' for i,m in enumerate(M))
gal=''.join(f'<button class="g {g[2]}" type="button" data-src="assets/images/{g[1]}" data-cap="{e(g[0])}" aria-label="Открыть фото: {e(g[0])}">{img(g[1],g[0],g[3])}<span>{g[0]}</span></button>' for g in G)
ws=''.join(f'<figure>{img(w[2],w[0],w[3])}<figcaption><b>{w[0]}</b>{w[1]}</figcaption></figure>' for w in W)
hrs=''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a,b in C['hours'])
tpl=open(f'{ROOT}/tools/template.html',encoding='utf8').read()
for k,v in dict(SVC=svc,CHIPS=chips,PRICES=pr,MASTERS=ms,GAL=gal,WS=ws,HRS=hrs,NAME=C['name'],PHONE=C['phone'],TEL=C['tel'],ADDR=C['address'],
 WA=wa('Здравствуйте! Хочу записаться на обслуживание.'),TG='https://t.me/'+C['tg'],ROUTE='https://yandex.ru/maps/?text='+C['address'].replace(' ','%20'),
 HERO=img('hero-workshop.jpg','Мастера у подъёмников в автосервисе','50% 50%',False),TEAM=img('work-brakes.jpg','Команда автосервиса','50% 30%'),
 CSS=open(f'{ROOT}/tools/style.css',encoding='utf8').read(),JS=open(f'{ROOT}/tools/main.js',encoding='utf8').read()).items():
    tpl=tpl.replace('{{'+k+'}}',v)
open(f'{ROOT}/index.html','w',encoding='utf8').write(tpl);print('ok',len(tpl))
