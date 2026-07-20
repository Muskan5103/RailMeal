from django.shortcuts import render, redirect
from .models import Order

def order_success(request):

    order_id = request.session.get("last_order_id")

    if not order_id:
        return redirect("home")

    order = Order.objects.get(id=order_id)

    return render(request, "order_success.html", {
        "order": order
    })






from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Order, OrderItem


@login_required(login_url="login")
def track_order(request):

    order = Order.objects.filter(
        user=request.user
    ).order_by("-created_at").first()

    order_items = []

    if order:
        order_items = OrderItem.objects.filter(order=order)

    return render(
        request,
        "track_order.html",
        {
            "order": order,
            "order_items": order_items,
        }
    )



from django.shortcuts import get_object_or_404

@login_required(login_url="login")
def track_order_detail(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    order_items = OrderItem.objects.filter(
        order=order
    )

    return render(
        request,
        "track_order.html",
        {
            "order": order,
            "order_items": order_items,
        }
    )

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Order, OrderRating


@login_required(login_url="login")
def rate_order(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user,
        status="Delivered"
    )

    if request.method == "POST":

        rating = request.POST.get("rating")
        review = request.POST.get("review")

        OrderRating.objects.update_or_create(
            order=order,
            defaults={
                "user": request.user,
                "rating": rating,
                "review": review,
            }
        )

        return redirect("order_history")

    return render(
        request,
        "rate_order.html",
        {
            "order": order
        }
    )



from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url="login")
def order_history(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "order_history.html",
        {
            "orders": orders,
        }
    )



from django.shortcuts import render, get_object_or_404
from .models import Order

@login_required
def invoice(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        "invoice.html",
        {
            "order": order
        }
    )


from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

@login_required
def invoice_pdf(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        f'attachment; filename="Invoice_{order.id}.pdf"'
    )

    doc = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>RailMeal Invoice</b>", styles["Title"]))

    story.append(Paragraph(f"Order ID: {order.id}", styles["BodyText"]))

    story.append(Paragraph(f"Customer: {order.name}", styles["BodyText"]))

    story.append(Paragraph(f"Phone: {order.phone}", styles["BodyText"]))

    story.append(Paragraph(f"Restaurant: {order.restaurant.name}", styles["BodyText"]))

    story.append(Paragraph(f"Train: {order.train_number}", styles["BodyText"]))

    story.append(Paragraph(f"Coach: {order.coach}", styles["BodyText"]))

    story.append(Paragraph(f"Seat: {order.seat}", styles["BodyText"]))

    story.append(Paragraph(f"Station: {order.station}", styles["BodyText"]))

    story.append(Paragraph(f"Payment: {order.payment_method}", styles["BodyText"]))

    story.append(Paragraph(f"Status: {order.status}", styles["BodyText"]))

    story.append(Paragraph(f"Total: ₹{order.total_amount}", styles["Heading2"]))

    doc.build(story)

    return response