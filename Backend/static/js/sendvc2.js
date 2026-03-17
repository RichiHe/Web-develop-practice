//整个网页加载完后再执行
function bindvcbut() {
    $("#vcbut").click(function (event){
        var $this = $(this);
        var em = $("#email").val();
        //alert(em);
        $.ajax({
            url: "/user/sendvcChangepwd?email="+em,
            method: "GET",
            success: function(result){
                var code = result["code"];
                if (code == 200){
//                    alert("ye");
                    this.value = "60";
                    $this.off("click");
                    var count = 60;
                    var timer = setInterval(function (){
                        $this.text(count);
                        count -= 1;
                        if(count <= 0){
                            clearInterval(timer);
                            $this.text("Get VC");
                            bindvcbut();
                        }
                    }, 1000);
                }
                console.log(result);
            },
            fail: function(error){
                console.log(error);
                alert(error);
            }
        });
    });
}

$(function (){
    bindvcbut();
});
