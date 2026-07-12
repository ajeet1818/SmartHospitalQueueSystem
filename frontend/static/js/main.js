document.addEventListener(
    "DOMContentLoaded",
    () => {

        const slides =
            document.querySelectorAll(
                ".hero-slide"
            );

        let current = 0;

        if (slides.length) {
            setInterval(() => {

                slides[current]
                    .classList
                    .remove("active");

                current =
                    (current + 1)
                    % slides.length;

                slides[current]
                    .classList
                    .add("active");

            }, 5000);
        }


        const observer =
            new IntersectionObserver(
                entries => {

                    entries.forEach(entry => {

                        if (
                            entry.isIntersecting
                        ) {
                            entry.target
                                .classList
                                .add("visible");
                        }
                    });

                },
                {
                    threshold: 0.15
                }
            );


        document
            .querySelectorAll(
                ".reveal"
            )
            .forEach(element => {
                observer.observe(element);
            });
    }
);