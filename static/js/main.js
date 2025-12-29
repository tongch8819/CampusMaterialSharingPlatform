// 全局通用函数
// 1. 提示框封装（替代alert）
function showToast(message, type = 'success') {
    // 创建toast元素
    const toast = document.createElement('div');
    toast.className = `toast position-fixed top-0 end-0 m-3 text-white ${type === 'success' ? 'bg-success' : 'bg-danger'}`;
    toast.role = 'alert';
    toast.innerHTML = `
        <div class="toast-body">
            ${message}
        </div>
    `;
    // 添加到页面
    document.body.appendChild(toast);
    // 显示并自动关闭
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    // 3秒后移除
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// 2. 检查登录状态
async function checkLoginStatus() {
    try {
        const response = await fetch('/api/user/status/');
        const result = await response.json();
        if (!result.is_login) {
            window.location.href = '/login/';
        }
    } catch (err) {
        console.error('检查登录状态失败：', err);
    }
}