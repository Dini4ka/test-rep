// Активируем скрытое поле загрузки через клик по изображению
document.querySelector('.avatar-container').addEventListener('click', function() {
    document.getElementById('id_avatar').click();
});

// Отправляем форму при выборе файла
document.getElementById('id_avatar').addEventListener('change', function() {
    document.getElementById('avatar-form').submit();
});