jQuery(document).ready(function($) {

	$(".headroom").headroom({
		"tolerance": 20,
		"offset": 50,
		"classes": {
			"initial": "animated",
			"pinned": "slideDown",
			"unpinned": "slideUp"
		}
	});

	// Navbar Shrink Effect
	$(window).scroll(function() {
		if ($(document).scrollTop() > 50) {
			$('.navbar-custom').addClass('navbar-shrink');
		} else {
			$('.navbar-custom').removeClass('navbar-shrink');
		}
	});

});