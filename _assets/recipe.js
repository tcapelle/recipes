const printButton = document.querySelector('#print')
printButton.hidden = false
printButton.addEventListener('click', () => window.print())

// Start with an ordinary Markdown list so the recipe also works without JS.
for (const item of document.querySelectorAll('.ingredients ul > li')) {
  const box = document.createElement('input')
  box.type = 'checkbox'
  const text = document.createElement('span')
  text.append(...item.childNodes)
  const label = document.createElement('label')
  label.append(box, text)
  item.append(label)
}

const viewer = document.querySelector('dialog')
if (viewer?.showModal) {
  const photos = [...document.querySelectorAll('.photos img')]
  const image = viewer.querySelector('img')
  const caption = viewer.querySelector('figcaption')
  let current = 0

  function show(index) {
    current = (index + photos.length) % photos.length
    const photo = photos[current]
    image.src = photo.src
    image.alt = photo.alt
    caption.textContent = `${current + 1} / ${photos.length} · ${photo.alt}`
  }

  photos.forEach((photo, index) => {
    photo.parentElement.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
      event.preventDefault()
      show(index)
      viewer.showModal()
    })
  })

  viewer.querySelector('.prev')?.addEventListener('click', () => show(current - 1))
  viewer.querySelector('.next')?.addEventListener('click', () => show(current + 1))
  viewer.querySelector('.close').addEventListener('click', () => viewer.close())
  viewer.addEventListener('click', event => {
    if (event.target === viewer) viewer.close()
  })
  viewer.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') show(current - 1)
    if (event.key === 'ArrowRight') show(current + 1)
  })
  let start
  image.addEventListener('touchstart', event => {
    start = event.touches[0].clientX
  }, { passive: true })
  image.addEventListener('touchend', event => {
    const delta = event.changedTouches[0].clientX - start
    if (Math.abs(delta) > 50) show(current - Math.sign(delta))
  })
}
