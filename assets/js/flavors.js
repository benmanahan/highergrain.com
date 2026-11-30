const flavorCards = [...document.querySelectorAll('.flavor-card')];
const flavorStage = document.querySelector('.flavor-stage');
const featuredImage = document.querySelector('#flavor-feature-image');
const flavorTitle = document.querySelector('#flavor-title');
const flavorDescription = document.querySelector('#flavor-description');
const flavorCount = document.querySelector('#flavor-count');

function selectFlavor(card) {
  const name = card.querySelector('span').textContent.trim();
  const image = card.querySelector('img');

  flavorCards.forEach((option) => {
    option.setAttribute('aria-pressed', String(option === card));
  });

  flavorStage.dataset.activeFlavor = card.dataset.flavor;
  featuredImage.src = image.getAttribute('src');
  featuredImage.alt = `Illustrated placeholder for ${name} puffed quinoa cereal`;
  flavorTitle.textContent = name;
  flavorDescription.textContent = card.dataset.description;
  flavorCount.textContent = `${card.dataset.index} / 04`;

  featuredImage.classList.remove('flavor-reveal');
  void featuredImage.offsetWidth;
  featuredImage.classList.add('flavor-reveal');
}

if (flavorCards.length && flavorStage && featuredImage && flavorTitle && flavorDescription && flavorCount) {
  flavorCards.forEach((card, index) => {
    card.addEventListener('click', () => selectFlavor(card));
    card.addEventListener('keydown', (event) => {
      const offsets = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: 2, ArrowUp: -2 };
      const offset = offsets[event.key];
      if (!offset) return;

      event.preventDefault();
      const next = flavorCards[(index + offset + flavorCards.length) % flavorCards.length];
      next.focus();
      selectFlavor(next);
    });
  });
}
