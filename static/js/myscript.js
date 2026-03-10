$('.plus-cart').click(function(){
    var id = $(this).attr("pid").toString();
    var quantityElement = this.parentNode.children[2];

    $.ajax({
        type: "GET",
        url: "/pluscart",
        data: {
            product_id: id
        },
        success: function(data) {
            quantityElement.innerText = data.quantity;
            $('#amount').text(data.amount);
            $('#totalamount').text(data.totalamount);
        },
        error: function(xhr, status, error) {
            console.error('Error:', error);
        }
    });
});

$('.minus-cart').click(function(){
    var id = $(this).attr("pid").toString();
    var quantityElement = this.parentNode.children[2];

    $.ajax({
        type: "GET",
        url: "/minuscart",
        data: {
            product_id: id
        },
        success: function(data) {
            quantityElement.innerText = data.quantity;
            $('#amount').text(data.amount);
            $('#totalamount').text(data.totalamount);
        },
        error: function(xhr, status, error) {
            console.error('Error:', error);
        }
    });
});

$('.remove-cart').click(function(){
    var id = $(this).attr("pid").toString();
    var cartRow = $(this).closest('tr');

    $.ajax({
        type: "GET",
        url: "/removecart",
        data: {
            product_id: id
        },
        success: function(data) {
            $('#amount').text(data.amount);
            $('#totalamount').text(data.totalamount);
            cartRow.remove();
        },
        error: function(xhr, status, error) {
            console.error('Error:', error);
        }
    });
});

$('.plus-wishlist, .minus-wishlist').click(function(){
    var id = $(this).attr("pid").toString();
    var endpoint = $(this).hasClass('plus-wishlist') ? "/pluswishlist" : "/minuswishlist";

    $.ajax({
        type: "GET",
        url: endpoint,
        data: {
            prod_id: id
        },
        success: function(data) {
            window.location.href = `/product-detail/${id}`;
        },
        error: function(xhr, status, error) {
            console.error('Error:', error);
        }
    });
});
