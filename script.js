const modal = document.querySelector('#lead-modal');
const topic = document.querySelector('#form-topic');
document.querySelectorAll('.open-modal').forEach(button => button.addEventListener('click', () => {
  topic.value = button.dataset.topic || 'Общий вопрос';
  modal.showModal();
  modal.querySelector('input[name="name"]').focus();
}));
document.querySelector('.modal-close').addEventListener('click', () => modal.close());
modal.addEventListener('click', event => { if (event.target === modal) modal.close(); });
document.querySelector('#lead-form').addEventListener('submit', event => {
  event.preventDefault();
  document.querySelector('.form-status').textContent = 'Демо-версия: отправка заявки пока не подключена. Контакты и почту добавим после получения данных от клиента.';
});
const menu = document.querySelector('.menu-toggle');
menu.addEventListener('click', () => {
  const open = document.querySelector('.nav').classList.toggle('is-open');
  menu.setAttribute('aria-expanded', String(open));
  menu.textContent = open ? '×' : '☰';
});
document.querySelectorAll('.nav a').forEach(a => a.addEventListener('click', () => {
  document.querySelector('.nav').classList.remove('is-open');
  menu.setAttribute('aria-expanded', 'false');
  menu.textContent = '☰';
}));

const galleryDialog = document.querySelector('#gallery-dialog');
if (galleryDialog) {
  const image = galleryDialog.querySelector('img');
  const caption = galleryDialog.querySelector('p');
  document.querySelectorAll('.gallery-open').forEach(button => button.addEventListener('click', () => {
    image.src = button.dataset.image;
    image.alt = button.dataset.caption;
    caption.textContent = button.dataset.caption + ' · временная иллюстрация, не работа компании';
    galleryDialog.showModal();
  }));
  galleryDialog.querySelector('.gallery-close').addEventListener('click', () => galleryDialog.close());
  galleryDialog.addEventListener('click', event => { if (event.target === galleryDialog) galleryDialog.close(); });
}
