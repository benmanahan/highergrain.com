const flavorCards = [...document.querySelectorAll('.flavor-card')];
const flavorStage = document.querySelector('.flavor-stage');
const featuredImage = document.querySelector('#flavor-feature-image');
const flavorTitle = document.querySelector('#flavor-title');

function selectFlavor(card) {
  const name = card.querySelector('.flavor-card-name').textContent.trim();

  flavorCards.forEach((option) => {
    option.setAttribute('aria-pressed', String(option === card));
  });

  flavorStage.dataset.activeFlavor = card.dataset.flavor;
  featuredImage.src = card.dataset.featureImage;
  featuredImage.alt = card.dataset.featureAlt;
  flavorTitle.textContent = name;

  featuredImage.classList.remove('flavor-reveal');
  void featuredImage.offsetWidth;
  featuredImage.classList.add('flavor-reveal');
}

if (flavorCards.length && flavorStage && featuredImage && flavorTitle) {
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
