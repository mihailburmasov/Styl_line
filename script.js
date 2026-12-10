const modal = document.querySelector('#lead-modal');
const topicLabel = document.querySelector('#modal-topic');
const hint = document.querySelector('#modal-hint');
document.querySelectorAll('.open-modal').forEach(button => button.addEventListener('click', () => {
  const topic = button.dataset.topic || 'Общий вопрос';
  const business = /бизнес|предприяти|торгов|витрин|прилав|стеллаж|офис|ресепшен|павильон|оборудован/i.test(topic);
  topicLabel.textContent = `Тема: ${topic}`;
  hint.textContent = business
    ? 'Для разговора пригодятся размеры помещения, назначение оборудования и план или техническое задание, если они есть.'
    : 'Для разговора пригодятся примерные размеры, фото помещения и пожелания по мебели, если они есть.';
  modal.showModal();
  modal.querySelector('.modal-call').focus();
}));
document.querySelector('.modal-close').addEventListener('click', () => modal.close());
modal.addEventListener('click', event => { if (event.target === modal) modal.close(); });
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
menu.addEventListener('click', () => {
  const open = nav.classList.toggle('is-open');
  menu.setAttribute('aria-expanded', String(open));
  menu.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
  menu.textContent = open ? '×' : '☰';
});
document.querySelectorAll('.nav a').forEach(a => a.addEventListener('click', () => {
  nav.classList.remove('is-open');
  menu.setAttribute('aria-expanded', 'false');
  menu.setAttribute('aria-label', 'Открыть меню');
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
