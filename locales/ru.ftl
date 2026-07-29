start-welcome =
    { $hi } Привет, { $name }!
    Это <b>Элементарный бот</b>, вот для чего я полезен:

kwork-desc =
    { $link_desc } <b>{ $name }, буду ждать твоего заказа по этой ссылке!</b>


business-desc =
    { $business_desc } Вот как я могу помочь малому бизнесу:


### Заявка

appointment-form =
    { $appointment_desc } <b>Составление заявки</b>

    <b>Имя:</b> {$name}
    <b>Телефон:</b> {$phone}

    <b>Описание:</b>
    {$description}

appointment-question-name =
    Как вас зовут?

appointment-question-phone =
    Напишите ваш номер телефона или поделитесь контактом.

appointment-question-description =
    Опишите, что необходимо сделать.

appointment-question-confirm =
    Проверьте данные в анкете выше и отправьте их.

appointment-confirm =
    { $check_desc } <b>Ваша заявка</b>

    <b>Имя:</b> {$name}
    <b>Телефон:</b> {$phone}

    <b>Описание:</b>
    {$description}

    Всё верно?

appointment-success =
    { $success } <b>Заявка отправлена!</b>

    Спасибо за обращение.
    Мы свяжемся с вами в ближайшее время.

appointment-cancelled =
    { $cancel_desc } Оформление заявки отменено.

appointment-invalid-name =
    Пожалуйста, напишите ваше имя текстом.

appointment-invalid-phone =
    Пожалуйста, напишите ваш номер телефона текстом.
    Или поделитесь контактом кнопкой.

appointment-invalid-description =
    Пожалуйста, опишите текстом, что необходимо сделать.

appointment-demo =
    <b> Заявка отправлена вам, потому что это демо-бот</b>
    Что сделаем дальше?


### Каналы

channel-welcome =
    { $channel_desc } Возможности для владельцев каналов:

subscription-success =
    { $success } Вы подписаны. Получите это секретное сообщение!

subscription-failed =
    { $error } Чтобы продолжить, подпишитесь на канал и нажмите "Проверить подписку" еще раз.

paid-post-payment-info =
    { $payment_desc } <b>Тестовая карта:</b>

    <b>Номер:</b> <code>4242 4242 4242 4242</code>
    <b>MM/YY:</b> <code>12/34</code>
    <b>CVC:</b> <code>123</code>

paid-post-title =
    ПУБЛИКАЦИЯ В КАНАЛ

paid-post-description =
    Оплатите тестовой картой покупку.

paid-post-send =
    { $payment_success } Оплата прошла успешно!

    Отправьте сообщение для публикации:
    <i>(поддерживаются картинки, видео, текст)</i>

paid-post-success =
    { $success } Ваше сообщение успешно опубликовано!

unsupported-post =
    { $error } Тип сообщения не поддерживается для публикации.

    Пришлите, пожалуйста, другое сообщение.

### Антиспам

antispam =
    { $antispam_desc } Слишком много запросов.
    Попробуйте снова через 30 секунд.